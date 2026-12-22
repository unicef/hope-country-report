import io
import zipfile

import pytest
from django.core.exceptions import ValidationError
from django.core.files import File
from django.core.files.uploadedfile import SimpleUploadedFile
from pypdf import PdfWriter

from hope_country_report.apps.power_query.validators import (
    MAX_TEMPLATE_SIZE,
    report_template_upload_to,
    validate_template_content,
    validate_template_extension,
    validate_template_mime_type,
    validate_template_size,
)

POLYGLOT_PDF_SVG = (
    b'%PDF-1.1\n<svg xmlns="http://www.w3.org/2000/svg" onload="alert(document.domain)">\n'
    b"  <script>alert(document.cookie)</script>\n"
    b"</svg>"
)


def _pdf_bytes() -> bytes:
    buffer = io.BytesIO()
    writer = PdfWriter()
    writer.add_blank_page(width=72, height=72)
    writer.write(buffer)
    return buffer.getvalue()


def _docx_bytes(document_xml: str = "<document/>", extra_files: dict[str, str] | None = None) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as z:
        z.writestr("[Content_Types].xml", "<Types/>")
        z.writestr("word/document.xml", document_xml)
        for name, body in (extra_files or {}).items():
            z.writestr(name, body)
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
    ],
)
def test_mime_type_accepts_generic_browser_mime(name, content_type):
    validate_template_mime_type(_upload(name, content_type=content_type))


def test_mime_type_accepts_stored_file_without_content_type():
    validate_template_mime_type(File(io.BytesIO(_pdf_bytes()), name="South_Sudan_SRCT_2026.pdf"))


@pytest.mark.parametrize(
    ("name", "content_type"),
    [
        ("template.pdf", "text/plain"),
        ("template.pdf", "text/html"),
        ("template.pdf", "image/svg+xml"),
        ("template.pdf", ""),
        ("template.docx", "application/zip"),
        ("template.docx", "text/plain"),
        ("template.docx", ""),
    ],
)
def test_mime_type_rejected(name, content_type):
    with pytest.raises(ValidationError):
        validate_template_mime_type(_upload(name, content_type=content_type))


@pytest.mark.django_db
@pytest.mark.parametrize("bad_mime", ["text/plain", "text/html", "image/svg+xml", ""])
def test_report_template_full_clean_rejects_bad_mime_on_field_file(bad_mime):
    """FieldFile wraps UploadedFile; full_clean must still reject invalid MIME types."""
    from hope_country_report.apps.power_query.models import ReportTemplate

    template = ReportTemplate(
        name=f"Bad MIME {bad_mime or 'empty'}",
        file_suffix=".pdf",
        doc=SimpleUploadedFile("valid.pdf", _pdf_bytes(), content_type=bad_mime),
    )

    with pytest.raises(ValidationError) as exc_info:
        template.full_clean()
    assert "doc" in exc_info.value.message_dict


@pytest.mark.django_db
def test_report_template_accepts_generic_mime_on_create():
    from hope_country_report.apps.power_query.models import ReportTemplate

    template = ReportTemplate(
        name="SSD SRCT 2026 create",
        file_suffix=".pdf",
        doc=SimpleUploadedFile(
            "South_Sudan_SRCT_2026.pdf",
            _pdf_bytes(),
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
            _pdf_bytes(),
            content_type="application/pdf",
        ),
    )
    template.name = "SSD SRCT 2026 renamed"

    template.full_clean()
    template.save()


@pytest.mark.parametrize(
    "payload",
    [
        b"<html>not a pdf</html>",
        b"%PDF-1.4\n%%EOF\n",
        POLYGLOT_PDF_SVG,
    ],
)
def test_content_rejects_fake_and_polyglot_pdf(payload):
    with pytest.raises(ValidationError):
        validate_template_content(_upload("fake.pdf", payload))


def test_content_rejects_plain_zip_as_docx():
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as z:
        z.writestr("notes.txt", "hi")
    with pytest.raises(ValidationError):
        validate_template_content(_upload("fake.docx", buffer.getvalue()))


def test_content_rejects_malformed_docx_xml():
    with pytest.raises(ValidationError):
        validate_template_content(_upload("bad.docx", _docx_bytes(document_xml="<document><unclosed>")))


def test_content_rejects_xxe_in_docx_xml():
    xxe = '<?xml version="1.0"?><!DOCTYPE foo [<!ENTITY xxe SYSTEM "file:///etc/passwd">]><doc>&xxe;</doc>'
    with pytest.raises(ValidationError):
        validate_template_content(_upload("xxe.docx", _docx_bytes(document_xml=xxe)))


def test_content_rejects_xxe_in_docx_rels():
    xxe = '<?xml version="1.0"?><!DOCTYPE foo [<!ENTITY xxe SYSTEM "file:///etc/passwd">]><Relationships/>'
    with pytest.raises(ValidationError):
        validate_template_content(_upload("xxe_rels.docx", _docx_bytes(extra_files={"_rels/.rels": xxe})))


def test_content_accepts_valid_docx():
    validate_template_content(_upload("ok.docx", _docx_bytes()))


def test_content_accepts_valid_pdf():
    validate_template_content(_upload("ok.pdf", _pdf_bytes()))


def test_size_rejected():
    with pytest.raises(ValidationError):
        validate_template_size(_upload("big.docx", b"x" * (MAX_TEMPLATE_SIZE + 1)))


def test_upload_to_is_server_generated():
    path = report_template_upload_to(None, "client-controlled.docx")
    assert path.startswith("reporttemplate/")
    assert path.endswith(".docx")
    assert "client" not in path
