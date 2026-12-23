import logging
import os
from collections.abc import Sequence
from typing import TYPE_CHECKING, Callable

import tablib
from admin_extra_buttons.decorators import button

from ..core.mixins import StaffGatedExtraButtonsMixin as ExtraButtonsMixin
from admin_extra_buttons.utils import HttpResponseRedirectToReferrer
from adminactions.helpers import AdminActionPermMixin
from adminfilters.autocomplete import AutoCompleteFilter
from adminfilters.mixin import AdminFiltersMixin
from constance import config
from django.conf import settings
from django.contrib import admin, messages
from django.contrib.admin import ModelAdmin
from django.contrib.admin.widgets import AdminFileWidget
from django.contrib.contenttypes.models import ContentType
from django.core.exceptions import ObjectDoesNotExist
from django.db import connections, models
from django.db.models import F, QuerySet
from django.db.models.sql.query import Query as SQLQuery
from django.http import Http404, HttpRequest, HttpResponse, HttpResponseRedirect, StreamingHttpResponse
from django.shortcuts import redirect, render
from django.template.response import TemplateResponse
from django.urls import reverse
from django.utils.html import format_html
from django.utils.module_loading import import_string
from django_celery_boost.admin import CeleryTaskModelAdmin
from smart_admin.mixins import DisplayAllMixin, LinkedObjectsMixin

from ...state import state
from ...utils.language import can_slice

from .utils import SAFE_BUILTINS, query_execution_guard, validate_safe_code
from ...utils.mail import send_document_password
from ...utils.perf import profile
from ..tenant.utils import get_selected_tenant
from .forms import ExplainQueryForm, FormatterTestForm, QueryForm, SelectDatasetForm
from .models import (
    ChartPage,
    Dataset,
    Formatter,
    Parametrizer,
    Query,
    ReportConfiguration,
    ReportDocument,
    ReportTemplate,
)
from .utils import to_dataset
from .widget import FormatterEditor

logger = logging.getLogger(__name__)


if TYPE_CHECKING:
    from typing import Any

    from django.contrib.admin.options import _ListFilterT

    from ...types.http import AuthHttpRequest
    from .models._base import FileProviderMixin
    from .processors import ProcessorStrategy

    _ListDisplayT = list[str | Callable[[Any], str | bool]] | tuple[str | Callable[[Any], str | bool],] | tuple[()]


class AutoProjectCol(admin.ModelAdmin):
    def get_list_display(self, request: "HttpRequest") -> "_ListDisplayT":
        base = super().get_list_display(request)
        if state.tenant is None:
            return ("country_office", *base)
        return base

    def get_list_filter(self, request: "HttpRequest") -> "Sequence[_ListFilterT]":
        base = super().get_list_filter(request)
        return (("country_office", AutoCompleteFilter), *base)

    def get_autocomplete_fields(self, request: HttpRequest) -> Sequence[str]:
        base = super().get_autocomplete_fields(request)
        return ("country_office", *base)


class TenantAwareAdminMixin:
    """Restrict admin querysets to the tenant selected by the user.

    Only superusers are allowed to see data of every CountryOffice. Everyone
    else is always tenant-scoped and, when no tenant is selected, sees nothing
    (fail closed) instead of falling back to an unfiltered queryset.
    """

    tenant_filter_field: "str|None" = None

    def get_tenant_filter_field(self) -> str:
        return self.tenant_filter_field or self.model.Tenant.tenant_filter_field  # type: ignore[attr-defined]

    def get_queryset(self, request: HttpRequest) -> "QuerySet[Any]":
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        tenant = get_selected_tenant()
        if tenant is None:
            return qs.none()
        return qs.filter(**{self.get_tenant_filter_field(): tenant})


class ReadOnlyArtifactAdminMixin:
    """Generated artifacts (datasets/documents) are never added or edited through the admin.

    Deletion is limited to superusers so cascades and maintenance still work, but a
    tenant user can never replace ``Dataset.file`` (the pickle deserialization sink).
    """

    def has_add_permission(self, request: HttpRequest) -> bool:
        return False

    def has_change_permission(self, request: HttpRequest, obj: "Any|None" = None) -> bool:
        return False

    def has_delete_permission(self, request: HttpRequest, obj: "Any|None" = None) -> bool:
        return bool(request.user.is_superuser)


@admin.register(Query)
class QueryAdmin(
    TenantAwareAdminMixin,
    AdminFiltersMixin,
    AutoProjectCol,
    CeleryTaskModelAdmin,
    ExtraButtonsMixin,
    DisplayAllMixin,
    AdminActionPermMixin,
    ModelAdmin[Query],
):
    list_display = ("name", "parent", "target", "owner", "active", "success", "last_run", "effective_status")
    search_fields = ("name",)
    list_filter = (
        ("target", AutoCompleteFilter),
        ("owner", AutoCompleteFilter),
        "active",
        "last_run",
    )
    linked_objects_template = None
    autocomplete_fields = ("target", "owner", "target")
    readonly_fields = ("sentry_error_id", "error_message", "info", "last_run", "version", "effective_status")
    change_form_template = None
    ordering = [F("last_run").desc(nulls_last=True)]
    form = QueryForm
    date_hierarchy = "datasets__last_run"

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("target", "owner")

    @admin.display(boolean=True)
    def success(self, obj: Query) -> bool:
        return not bool(obj.error_message)

    def change_view(
        self, request: "HttpRequest", object_id: str, form_url: str = "", extra_context: "dict[str, Any] | None" = None
    ) -> "HttpResponse":
        return super().change_view(request, object_id, form_url, extra_context)

    @button(
        label="Inspect",
        icon="search",
        permission=lambda r, o, handler: handler.model_admin.has_queue_permission("inspect", r, o),
    )
    def celery_inspect(self, request: HttpRequest, pk: int) -> HttpResponse:
        self.object = self.get_object(request, pk)
        ctx = self.get_common_context(request, pk=pk, object=self.object)
        ctx["object"] = self.object
        return render(
            request,
            f"admin/power_query/{self.model._meta.model_name}/inspect.html",
            ctx,
        )

    def has_queue_permission(self, perm, request: HttpRequest, o: "Query | None") -> bool:
        opts = self.model._meta
        return request.user.has_perm(f"{opts.app_label}.change_{opts.model_name}", o)

    @button()
    def notification(self, request: HttpRequest, pk: str) -> HttpResponse:
        obj = self.get_object(request, pk)
        try:
            url = reverse("admin:stream_event_change", args=[obj.event.pk])
        except ObjectDoesNotExist:
            url = reverse("admin:stream_event_add")
            url += f"?query={obj.pk}&office={obj.country_office_id}"
        return HttpResponseRedirect(url)

    @button(permission=lambda r, o, handler: handler.model_admin.has_queue_permission("explain", r, o))
    def explain(self, request: HttpRequest, pk: int) -> HttpResponse:
        context = self.get_common_context(request, pk)
        if request.method == "POST":
            form = ExplainQueryForm(request.POST)
            if form.is_valid():
                q = form.cleaned_data["query"]
                try:
                    ct: ContentType = form.cleaned_data["target"]
                    code = f"""sql={q}.query"""
                    locals_ = {"conn": ct.model_class().objects}
                    validate_safe_code(code)
                    with query_execution_guard():
                        exec(code, {"__builtins__": SAFE_BUILTINS}, locals_)
                    sql = locals_.get("sql")
                    if not isinstance(sql, SQLQuery):
                        raise ValueError("Only Django QuerySet expressions are allowed for EXPLAIN")
                    sql_text = str(sql)
                    cursor = connections[settings.POWER_QUERY_DB_ALIAS].cursor()
                    context["sql"] = sql_text
                    cursor.execute(f"EXPLAIN ANALYZE {sql_text}")
                    headers = [d[0] for d in cursor.description]
                    result = cursor.fetchall()
                    context.update(result=result, sql=sql_text, headers=headers, alias=settings.POWER_QUERY_DB_ALIAS)
                except Exception as e:
                    self.message_error_to_user(request, e)
                self.message_user(request, code)
        else:
            form = ExplainQueryForm(initial={"query": "conn.all()", "target": None})

        context["form"] = form
        return render(request, "admin/power_query/query/explain.html", context)

    @button()
    def datasets(self, request: HttpRequest, pk: int) -> HttpResponseRedirect:
        obj = self.get_object(request, str(pk))
        try:
            url = reverse("admin:power_query_dataset_changelist")
            return HttpResponseRedirect(f"{url}?query__exact={obj.pk}")
        except Exception as e:  # pragma: no cover
            self.message_user(request, f"{e.__class__.__name__}: {e}", messages.ERROR)

    @button(
        visible=settings.DEBUG,
        permission=lambda r, o, handler: handler.model_admin.has_queue_permission("run", r, o),
    )
    def run(self, request: HttpRequest, pk: int) -> HttpResponse:
        ctx = self.get_common_context(request, pk, title="Run results")
        query = self.get_object(request, str(pk))
        if query is None:
            return self._get_obj_does_not_exist_redirect(request, self.opts, str(pk))
        results = query.execute_matrix(persist=True)
        self.message_user(request, "Done", messages.SUCCESS)
        ctx["results"] = results
        return render(request, "admin/power_query/query/run_result.html", ctx)

    @button(permission=lambda r, o, handler: handler.model_admin.has_queue_permission("preview", r, o))
    def preview(self, request: HttpRequest, pk: int) -> HttpResponse | HttpResponseRedirect:
        obj: Query = self.get_object(request, str(pk))
        try:
            context = self.get_common_context(request, pk, title="Results")
            if obj.parametrizer:
                args = obj.parametrizer.get_matrix()[0]
            else:
                args = {}
            if settings.POWER_QUERY_EXECUTION_MODE == "runner":
                from celery import chain

                from .celery_tasks import preview_query, store_preview_result

                chain(
                    preview_query.s(obj.pk, args).set(queue=settings.POWER_QUERY_RUNNER_QUEUE),
                    store_preview_result.s().set(queue=settings.CELERY_TASK_DEFAULT_QUEUE),
                ).apply_async()
                self.message_user(
                    request,
                    "Preview queued. Results will appear under Datasets.",
                    messages.INFO,
                )
                return HttpResponseRedirect(reverse("admin:power_query_query_change", args=[obj.pk]))
            with profile() as timing:
                ds, extra = obj.run(False, args, use_existing=True, preview=True)
            ret = ds.data

            context["type"] = type(ret).__name__
            context["raw"] = ret
            context["info"] = extra
            context["title"] = f"Result of {obj.name} ({type(ret).__name__})"
            context["timing"] = timing
            try:
                if isinstance(ret, QuerySet):
                    ret = ret[: config.PQ_SAMPLE_PAGE_SIZE]
                    context["queryset"] = ret
                elif isinstance(ret, str | int):
                    context["result"] = str(ret)
                elif isinstance(ret, dict):
                    context["result"] = ret
                elif isinstance(ret, tablib.Dataset):
                    context["dataset"] = ret[: config.PQ_SAMPLE_PAGE_SIZE]
                elif can_slice(ret):
                    context["result"] = ret[: config.PQ_SAMPLE_PAGE_SIZE]
                else:
                    self.message_user(
                        request, f"Query does not returns a valid result. It returned {type(ret)}", messages.WARNING
                    )
                return render(request, "admin/power_query/query/preview.html", context)
            except Exception as e:
                logger.exception(e)
                self.message_user(request, f"Error {e.__class__.__name__} processing {ret}: {e}", messages.ERROR)
        except Exception as e:
            logger.exception(e)
            self.message_user(request, f"{e.__class__.__name__}: {e}", messages.ERROR)
        return HttpResponseRedirectToReferrer(request)

    @button()
    def see_children(self, request: HttpRequest, pk: int) -> "HttpResponse":
        url = reverse("admin:power_query_query_changelist")
        return redirect(f"{url}?parent__id={pk}")

    def get_changeform_initial_data(self, request: HttpRequest) -> "dict[str, Any]":
        ct = ContentType.objects.filter(id=request.GET.get("ct", 0)).first()
        return {"code": "result=conn.all()", "name": ct, "target": ct, "owner": request.user}


class FileProviderAdmin(admin.ModelAdmin):
    actions = ["check_files"]

    def check_files(self, request: "HttpRequest", queryset: "QuerySet[Any, Any]") -> None:
        m: FileProviderMixin
        for m in queryset.all():
            try:
                if m.file and not m.file.exists():
                    m.file = None
                    m.save()
            except Exception:
                pass

    @button()
    def _check_files(self, request: HttpRequest) -> HttpResponse:
        self.check_files(request, self.model.objects.all())


@admin.register(Dataset)
class DatasetAdmin(
    TenantAwareAdminMixin,
    ReadOnlyArtifactAdminMixin,
    AdminFiltersMixin,
    ExtraButtonsMixin,
    DisplayAllMixin,
    AdminActionPermMixin,
    FileProviderAdmin,
    ModelAdmin[Dataset],
):
    search_fields = ("query__name",)
    list_display = (
        "query",
        "last_run",
        "dataset_type",
        "target_type",
        "size",
        "arguments",
    )
    list_filter = (
        ("query__target", AutoCompleteFilter),
        ("query", AutoCompleteFilter),
        "last_run",
    )
    change_form_template = None
    readonly_fields = ("last_run", "query", "info", "file", "size")
    date_hierarchy = "last_run"

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("query", "query__target")

    def has_add_permission(self, request: HttpRequest) -> bool:
        return False

    def arguments(self, obj: "Any") -> str:
        return obj.info.get("arguments")

    def dataset_type(self, obj: "Any") -> str:
        return obj.info.get("type")

    def target_type(self, obj: "Any") -> str:
        return obj.query.target

    @button(visible=lambda btn: "change" in btn.context["request"].path)
    def analyze(self, request: HttpRequest, pk: int) -> HttpResponse:
        context = self.get_common_context(request, pk, title="Results")
        return render(request, "admin/power_query/query/analyze.html", context)

    @button(visible=lambda btn: "change" in btn.context["request"].path)
    def preview(self, request: HttpRequest, pk: int) -> HttpResponse:
        obj = self.get_object(request, str(pk))
        try:
            context = self.get_common_context(request, pk, title="Results")
            data = obj.data
            with profile() as timing:
                context["dataset"] = to_dataset(data)
            context["timing"] = timing
            return render(request, "admin/power_query/query/preview.html", context)
        except Exception as e:
            logger.exception(e)
            self.message_user(request, f"{e.__class__.__name__}: {e}", messages.ERROR)


@admin.register(Formatter)
class FormatterAdmin(
    TenantAwareAdminMixin,
    ExtraButtonsMixin,
    DisplayAllMixin,
    AdminActionPermMixin,
    ModelAdmin[Formatter],
):
    list_display = ("name", "strategy", "content_type")
    search_fields = ("name",)
    list_filter = ("processor",)
    change_form_template = None
    autocomplete_fields = ("country_office", "template")

    formfield_overrides = {
        models.TextField: {"widget": FormatterEditor(theme="abcdef")},
    }

    def strategy(self, obj: Formatter) -> str:
        return obj.processor.label

    @button(visible=lambda btn: "change" in btn.context["request"].path)
    def test(self, request: HttpRequest, pk: int) -> HttpResponse:
        context = self.get_common_context(request, pk)
        form = FormatterTestForm()
        try:
            if request.method == "POST":
                form = FormatterTestForm(request.POST)
                if form.is_valid():
                    fmt: Formatter = self.object
                    dataset: Dataset = form.cleaned_data["dataset"]
                    results = fmt.render({"dataset": dataset})
                    return HttpResponse(results, content_type=fmt.content_type)
        except Exception as e:
            logger.exception(e)
            self.message_user(request, f"{e.__class__.__name__}: {e}", messages.ERROR)
        context["form"] = form
        return render(request, "admin/power_query/formatter/test.html", context)


class _DownloadMediaFileProxy:
    def __init__(self, field_file: "Any") -> None:
        self._field_file = field_file

    @property
    def url(self) -> str:
        return reverse("download-media", args=[self._field_file.name])

    def __str__(self) -> str:
        return str(self._field_file)


class DownloadMediaAdminFileWidget(AdminFileWidget):
    def get_context(self, name: str, value: "Any", attrs: "Any") -> dict[str, "Any"]:
        context = super().get_context(name, value, attrs)
        if context["widget"].get("is_initial") and value and getattr(value, "name", None):
            context["widget"]["value"] = _DownloadMediaFileProxy(value)
        return context


@admin.register(ReportTemplate)
class ReportTemplateAdmin(
    TenantAwareAdminMixin,
    AdminFiltersMixin,
    ExtraButtonsMixin,
    AdminActionPermMixin,
    ModelAdmin[ReportTemplate],
):
    list_display = (
        "name",
        "doc_link",
        "file_suffix",
    )
    search_fields = ("name",)
    list_filter = ("file_suffix",)
    autocomplete_fields = ("country_office",)

    @admin.display(description="Doc", ordering="doc")
    def doc_link(self, obj: ReportTemplate) -> str:
        if not obj.doc:
            return "-"
        return format_html('<a href="{}">{}</a>', reverse("download-media", args=[obj.doc.name]), obj.doc.name)

    def formfield_for_dbfield(self, db_field: models.Field, request: HttpRequest, **kwargs: "Any") -> "Any":
        if db_field.name == "doc":
            kwargs["widget"] = DownloadMediaAdminFileWidget
        return super().formfield_for_dbfield(db_field, request, **kwargs)

    @button()
    def download(self, request: HttpRequest, pk: str) -> HttpResponse | StreamingHttpResponse:
        tpl = self.get_object(request, pk)
        if tpl is None or not tpl.doc:
            raise Http404
        response = StreamingHttpResponse(tpl.doc, content_type="application/force-download")
        response["Content-Disposition"] = f'attachment; filename="{os.path.basename(tpl.doc.name)}"'
        response["X-Content-Type-Options"] = "nosniff"
        return response

    @button()
    def preview(self, request: "HttpRequest", pk: int) -> HttpResponse:
        context = self.get_common_context(request, pk)
        if request.method == "POST":
            form = SelectDatasetForm(request.POST)
            if form.is_valid():
                processor: "type[ProcessorStrategy]" = import_string(form.cleaned_data["processor"])
                fmt = Formatter(
                    template=self.object,
                    processor=processor,
                    code="",
                )
                content = processor(fmt).process({"dataset": form.cleaned_data["dataset"]})
                return HttpResponse(content, content_type=processor.content_type)
        else:
            form = SelectDatasetForm()
        context["form"] = form
        return render(request, "admin/power_query/reporttemplate/preview.html", context)


@admin.register(ReportConfiguration)
class ReportConfigurationAdmin(
    TenantAwareAdminMixin,
    AdminFiltersMixin,
    CeleryTaskModelAdmin,
    AutoProjectCol,
    LinkedObjectsMixin,
    ExtraButtonsMixin,
    AdminActionPermMixin,
    ModelAdmin[ReportConfiguration],
):
    list_display = (
        "name",
        "country_office",
        "updated_on",
        "last_run",
        "owner",
        "schedule",
        "compress",
        "protect",
        "effective_status",
    )
    autocomplete_fields = ("query", "owner")
    filter_horizontal = ["limit_access_to", "formatters", "notify_to"]
    readonly_fields = (
        "last_run",
        "sentry_error_id",
        "error_message",
        "version",
        "effective_status",
    )
    list_filter = (
        ("country_office", AutoCompleteFilter),
        ("owner", AutoCompleteFilter),
        ("query", AutoCompleteFilter),
        ("formatters", AutoCompleteFilter),
        "last_run",
    )
    search_fields = ("name", "query__name")
    ordering = ("-updated_on",)
    change_form_template = "admin/power_query/report/change_form.html"
    date_hierarchy = "last_run"
    linked_objects_hide_empty = False
    object: "ReportConfiguration"

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("query", "country_office", "owner")

    def has_queue_permission(self, perm, request: HttpRequest, o: "ReportConfiguration | None") -> bool:
        opts = self.model._meta
        return request.user.has_perm(f"{opts.app_label}.change_{opts.model_name}", o)

    def get_changeform_initial_data(self, request: HttpRequest) -> "dict[str, Any]":
        kwargs: dict[str, Any] = {"owner": request.user}
        if "q" in request.GET:
            q = Query.objects.get(pk=request.GET["q"])
            kwargs["query"] = q
            kwargs["name"] = f"Report for {q.name}"
            kwargs["notify_to"] = [request.user]
        return kwargs

    @button(
        label="Inspect",
        icon="search",
        permission=lambda r, o, handler: handler.model_admin.has_queue_permission("inspect", r, o),
    )
    def celery_inspect(self, request: HttpRequest, pk: int) -> HttpResponse:
        self.object = self.get_object(request, pk)
        ctx = self.get_common_context(request, pk=pk, object=self.object)
        ctx["object"] = self.object
        return render(
            request,
            f"admin/power_query/{self.model._meta.model_name}/inspect.html",
            ctx,
        )

    @button(visible=lambda btn: "change" in btn.context["request"].path)
    def execute(self, request: HttpRequest, pk: int) -> HttpResponse:
        obj = self.get_object(request, pk)
        if settings.POWER_QUERY_EXECUTION_MODE == "runner":
            obj.queue()
            self.message_user(request, "Report queued. Documents will appear under Documents.", messages.INFO)
            return HttpResponseRedirect(obj.get_admin_url())
        ctx = self.get_common_context(request, pk, title="Execution results")
        try:
            results = self.object.execute(run_query=True)
            errors = [r[1] for r in results if isinstance(r[1], Exception)]
            if len(results) == 1 and isinstance(results[0][0], BaseException):
                self.message_user(request, results[0][1], messages.ERROR)
                results = []
            elif len(errors) == 0:
                self.message_user(request, "Documents creation success", messages.SUCCESS)
            elif len(errors) == len(results):
                self.message_user(request, "All documents failed", messages.ERROR)
            else:
                self.message_user(request, "Documents created with errors", messages.WARNING)
            ctx["results"] = results
            return render(request, "admin/power_query/report/exec.html", ctx)
        except Exception as e:
            logger.exception(e)
            self.message_user(request, f"{e.__class__.__name__}: {e}", messages.ERROR)


@admin.register(Parametrizer)
class QueryArgsAdmin(
    TenantAwareAdminMixin,
    AdminFiltersMixin,
    AutoProjectCol,
    LinkedObjectsMixin,
    ExtraButtonsMixin,
    DisplayAllMixin,
    AdminActionPermMixin,
    ModelAdmin[Parametrizer],
):
    list_display = ("name", "code", "system")
    list_filter = ("system",)
    search_fields = ("name", "code")
    json_enabled = True

    @button()
    def preview(self, request: HttpRequest, pk: int) -> TemplateResponse:
        context = self.get_common_context(request, pk, title="Execution Plan")
        return TemplateResponse(request, "admin/power_query/queryargs/preview.html", context)

    @button()
    def refresh(self, request: HttpRequest, pk: int) -> None:
        obj = self.get_object(request, str(pk))
        obj.refresh()


@admin.register(ReportDocument)
class ReportDocumentAdmin(
    TenantAwareAdminMixin,
    ReadOnlyArtifactAdminMixin,
    AdminFiltersMixin,
    LinkedObjectsMixin,
    FileProviderAdmin,
    ExtraButtonsMixin,
    DisplayAllMixin,
    AdminActionPermMixin,
    ModelAdmin[ReportDocument],
):
    list_display = ("title", "content_type", "report", "file", "compressed", "protected")
    list_filter = (("report", AutoCompleteFilter), "report__compress", "report__protect")
    search_fields = ("title",)
    date_hierarchy = "dataset__last_run"
    readonly_fields = ("arguments", "report", "dataset", "content_type", "formatter", "info", "size")

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("report__query", "dataset", "formatter")

    def has_add_permission(self, request: HttpRequest) -> bool:
        return False

    @button()
    def download(self, request: HttpRequest, pk: str) -> HttpResponse | StreamingHttpResponse:
        doc = self.get_object(request, pk)
        # Stream through the storage backend (``Storage.path()`` is not supported
        # by AzureStorage, so ``download_media`` would break for private blobs).
        response = StreamingHttpResponse(doc.file, content_type="application/force-download")
        response["Content-Disposition"] = f'attachment; filename="{doc.filename}"'
        return response

    @button()
    def resend_password(self, request: "AuthHttpRequest", pk: str) -> HttpResponse:
        obj: ReportDocument = self.get_object(request, pk)
        s = send_document_password(request.user, obj.report)
        self.message_user(request, f"{s}")


@admin.register(ChartPage)
class ChartPageAdmin(
    TenantAwareAdminMixin,
    AdminFiltersMixin,
    LinkedObjectsMixin,
    ExtraButtonsMixin,
    DisplayAllMixin,
    AdminActionPermMixin,
    ModelAdmin[ChartPage],
):
    list_display = ("title", "query", "country_office", "template")
