import io
import zipfile

import pytest
from django.core.exceptions import ValidationError
from django.core.files import File
from django.core.files.uploadedfile import SimpleUploadedFile

from hope_country_report.apps.power_query.validators import (
    MAX_TEMPLATE_SIZE,
    report_template_upload_to,
    validate_template_content,
    validate_template_extension,
    validate_template_mime_type,
    validate_template_size,
)


def _docx_bytes() -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as z:
        z.writestr("[Content_Types].xml", "<Types/>")
        z.writestr("word/document.xml", "<document/>")
    return buffer.getvalue()


def _upload(name: str, content: bytes = b"x", content_type: str | None = None) -> SimpleUploadedFile:
    if content_type is None:
        content_type = (
            "application/pdf"
            if name.lower().endswith(".pdf")
            else "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
    return SimpleUploadedFile(name, content, content_type=content_type)


@pytest.mark.parametrize("name", ["evil.html", "evil.svg", "archive.zip", "run.exe", "noext"])
def test_extension_rejected(name):
    with pytest.raises(ValidationError):
        validate_template_extension(_upload(name))


@pytest.mark.parametrize("name", ["template.docx", "template.pdf", "TEMPLATE.PDF"])
def test_extension_accepted(name):
    validate_template_extension(_upload(name))


@pytest.mark.parametrize("name", ["template.docx", "template.pdf", "TEMPLATE.PDF"])
def test_mime_type_accepted(name):
    validate_template_mime_type(_upload(name))


@pytest.mark.parametrize(
    ("name", "content_type"),
    [
        ("template.pdf", "application/octet-stream"),
        ("template.docx", "application/octet-stream"),
        ("template.pdf", ""),
        ("template.docx", ""),
    ],
)
def test_mime_type_accepts_generic_browser_mime(name, content_type):
    validate_template_mime_type(_upload(name, content_type=content_type))


def test_mime_type_accepts_stored_file_without_content_type():
    validate_template_mime_type(File(io.BytesIO(b"%PDF-1.4\n"), name="South_Sudan_SRCT_2026.pdf"))


@pytest.mark.parametrize(
    ("name", "content_type"),
    [
        ("template.pdf", "text/html"),
        ("template.docx", "application/zip"),
    ],
)
def test_mime_type_rejected(name, content_type):
    with pytest.raises(ValidationError):
        validate_template_mime_type(_upload(name, content_type=content_type))


@pytest.mark.django_db
def test_report_template_accepts_generic_mime_on_create():
    from hope_country_report.apps.power_query.models import ReportTemplate

    template = ReportTemplate(
        name="SSD SRCT 2026 create",
        file_suffix=".pdf",
        doc=SimpleUploadedFile(
            "South_Sudan_SRCT_2026.pdf",
            b"%PDF-1.4\n%%EOF\n",
            content_type="application/octet-stream",
        ),
    )

    template.full_clean()


@pytest.mark.django_db
def test_report_template_full_clean_on_existing_file():
    from testutils.factories import ReportTemplateFactory

    template = ReportTemplateFactory(
        name="SSD SRCT 2026 existing",
        file_suffix=".pdf",
        doc=SimpleUploadedFile(
            "South_Sudan_SRCT_2026.pdf",
            b"%PDF-1.4\n%%EOF\n",
            content_type="application/pdf",
        ),
    )
    template.name = "SSD SRCT 2026 renamed"

    template.full_clean()
    template.save()


def test_content_rejects_fake_pdf():
    with pytest.raises(ValidationError):
        validate_template_content(_upload("fake.pdf", b"<html>not a pdf</html>"))


def test_content_rejects_plain_zip_as_docx():
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as z:
        z.writestr("notes.txt", "hi")
    with pytest.raises(ValidationError):
        validate_template_content(_upload("fake.docx", buffer.getvalue()))


def test_content_accepts_valid_docx():
    validate_template_content(_upload("ok.docx", _docx_bytes()))


def test_content_accepts_valid_pdf():
    validate_template_content(_upload("ok.pdf", b"%PDF-1.7\n..."))


def test_size_rejected():
    with pytest.raises(ValidationError):
        validate_template_size(_upload("big.docx", b"x" * (MAX_TEMPLATE_SIZE + 1)))


def test_upload_to_is_server_generated():
    path = report_template_upload_to(None, "client-controlled.docx")
    assert path.startswith("reporttemplate/")
    assert path.endswith(".docx")
    assert "client" not in path
