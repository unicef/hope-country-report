import io

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from pypdf import PdfWriter
from strategy_field.utils import fqn

from hope_country_report.apps.power_query.models import ReportTemplate
from hope_country_report.apps.power_query.processors import ToHTML

POLYGLOT_PDF_SVG = (
    b'%PDF-1.1\n<svg xmlns="http://www.w3.org/2000/svg" onload="alert(document.domain)">\n'
    b"  <script>alert(document.cookie)</script>\n"
    b"</svg>"
)


def _valid_pdf_bytes() -> bytes:
    buffer = io.BytesIO()
    writer = PdfWriter()
    writer.add_blank_page(width=72, height=72)
    writer.write(buffer)
    return buffer.getvalue()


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
                _valid_pdf_bytes(),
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


@pytest.mark.django_db
@pytest.mark.parametrize(
    ("name", "content", "content_type", "expected_error"),
    [
        ("Polyglot text/plain", POLYGLOT_PDF_SVG, "text/plain", "Unsupported template MIME type."),
        ("Polyglot application/pdf", POLYGLOT_PDF_SVG, "application/pdf", "File is not a valid PDF."),
        ("Valid PDF text/plain", None, "text/plain", "Unsupported template MIME type."),
        ("Valid PDF text/html", None, "text/html", "Unsupported template MIME type."),
    ],
)
def test_admin_report_template_add_rejects_bad_mime_and_polyglot(
    client, admin_user, name, content, content_type, expected_error
):
    client.force_login(admin_user)
    payload = _valid_pdf_bytes() if content is None else content

    add_url = reverse("admin:power_query_reporttemplate_add")
    response = client.post(
        add_url,
        {
            "name": name,
            "file_suffix": ".pdf",
            "doc": SimpleUploadedFile("testSVG_2.pdf", payload, content_type=content_type),
            "_save": "Save",
        },
    )

    assert response.status_code == 200
    assert expected_error in response.content.decode()
    assert not ReportTemplate.objects.filter(name=name).exists()


@pytest.mark.django_db
def test_admin_report_template_links_and_download_headers(client, admin_user):
    from testutils.factories import ReportTemplateFactory

    client.force_login(admin_user)
    template = ReportTemplateFactory(name="Downloadable PDF")
    expected_media_url = reverse("download-media", args=[template.doc.name])

    # Changelist uses authenticated /media/<path> route
    changelist_res = client.get(reverse("admin:power_query_reporttemplate_changelist"))
    assert changelist_res.status_code == 200
    assert f'href="{expected_media_url}"' in changelist_res.content.decode()

    # Change form file widget uses authenticated /media/<path> route
    change_res = client.get(reverse("admin:power_query_reporttemplate_change", args=[template.pk]))
    assert change_res.status_code == 200
    assert f'href="{expected_media_url}"' in change_res.content.decode()

    # Downloading via /media/<path> forces attachment + nosniff
    media_res = client.get(expected_media_url)
    assert media_res.status_code == 200
    assert media_res.headers["Content-Type"] == "application/force-download"
    assert media_res.headers["Content-Disposition"].startswith("attachment; filename=")
    assert media_res.headers["X-Content-Type-Options"] == "nosniff"

    # Downloading via Admin Download button forces attachment + nosniff
    btn_url = reverse("admin:power_query_reporttemplate_download", args=[template.pk])
    btn_res = client.get(btn_url)
    assert btn_res.status_code == 200
    assert btn_res.headers["Content-Type"] == "application/force-download"
    assert btn_res.headers["Content-Disposition"].startswith("attachment; filename=")
    assert btn_res.headers["X-Content-Type-Options"] == "nosniff"
