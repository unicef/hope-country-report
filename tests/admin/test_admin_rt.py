import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from strategy_field.utils import fqn

from hope_country_report.apps.power_query.models import ReportTemplate
from hope_country_report.apps.power_query.processors import ToHTML


@pytest.fixture()
def report_template():
    from testutils.factories import ReportTemplateFactory

    return ReportTemplateFactory()


@pytest.fixture()
def dataset():
    from testutils.factories import DatasetFactory

    return DatasetFactory()


def test_templeta_preview(report_template, dataset, django_app, admin_user):
    url = reverse("admin:power_query_reporttemplate_preview", args=[report_template.pk])
    res = django_app.get(url, user=admin_user)
    res.forms["template-form"]["dataset"] = dataset.pk
    res.forms["template-form"]["processor"] = fqn(ToHTML)

    res = res.forms["template-form"].submit()
    assert res.status_code == 200


@pytest.mark.django_db
def test_admin_report_template_add_and_change_with_generic_pdf_mime(client, admin_user):
    client.force_login(admin_user)

    add_url = reverse("admin:power_query_reporttemplate_add")
    response = client.post(
        add_url,
        {
            "name": "SSD SRCT 2026",
            "file_suffix": ".pdf",
            "doc": SimpleUploadedFile(
                "South_Sudan_SRCT_2026.pdf",
                b"%PDF-1.4\n%%EOF\n",
                content_type="application/octet-stream",
            ),
            "_save": "Save",
        },
    )
    assert response.status_code == 302
    template = ReportTemplate.objects.get(name="SSD SRCT 2026")

    change_url = reverse("admin:power_query_reporttemplate_change", args=[template.pk])
    response = client.post(
        change_url,
        {
            "name": "SSD SRCT 2026 renamed",
            "file_suffix": template.file_suffix,
            "_save": "Save",
        },
    )
    assert response.status_code == 302
    template.refresh_from_db()
    assert template.name == "SSD SRCT 2026 renamed"
