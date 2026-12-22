import io
import uuid
import zipfile
from pathlib import Path

from defusedxml import DefusedXmlException
from defusedxml import ElementTree as DefusedET
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import UploadedFile
from pypdf import PdfReader
from pypdf.errors import PyPdfError

ALLOWED_TEMPLATE_EXTENSIONS = frozenset({".docx", ".pdf"})
ALLOWED_TEMPLATE_MIME_TYPES = {
    ".docx": frozenset({"application/vnd.openxmlformats-officedocument.wordprocessingml.document"}),
    ".pdf": frozenset({"application/pdf"}),
}
MAX_TEMPLATE_SIZE = 10 * 1024 * 1024
MAX_DOCX_UNCOMPRESSED_SIZE = 50 * 1024 * 1024


def report_template_upload_to(instance, filename: str) -> str:
    """Server-generated storage path (never trust the client filename)."""
    return f"reporttemplate/{uuid.uuid4().hex}{Path(filename).suffix.lower()}"


def validate_template_extension(value) -> None:
    if Path(value.name).suffix.lower() not in ALLOWED_TEMPLATE_EXTENSIONS:
        raise ValidationError(
            "Unsupported template type. Only .docx and .pdf files are allowed.",
            code="invalid_extension",
        )


def validate_template_size(value) -> None:
    if value.size and value.size > MAX_TEMPLATE_SIZE:
        raise ValidationError(
            f"Template is too large (max {MAX_TEMPLATE_SIZE // (1024 * 1024)} MB).",
            code="file_too_large",
        )


def validate_template_mime_type(value) -> None:
    """Reject a client-declared MIME type that does not match the extension."""
    if getattr(value, "_committed", False):
        return

    suffix = Path(value.name).suffix.lower()
    allowed = ALLOWED_TEMPLATE_MIME_TYPES.get(suffix, frozenset())

    raw_content_type = getattr(value, "content_type", None)
    inner = getattr(value, "file", None)
    if raw_content_type is None:
        raw_content_type = getattr(inner, "content_type", None)

    is_uploaded = isinstance(value, UploadedFile) or isinstance(inner, UploadedFile)
    content_type = (raw_content_type or "").split(";", 1)[0].strip().lower()

    if not is_uploaded and not content_type:
        return

    if is_uploaded and content_type == "application/octet-stream":
        return

    if content_type not in allowed:
        raise ValidationError(
            "Unsupported template MIME type.",
            code="invalid_mime_type",
        )


def _read_all_bytes(value) -> bytes:
    if getattr(value, "closed", False):
        value.open("rb")
    try:
        value.seek(0)
        return value.read()
    finally:
        if not getattr(value, "closed", False):
            value.seek(0)


def validate_template_content(value) -> None:
    """Validate magic bytes and file structure so the extension cannot be spoofed."""
    suffix = Path(value.name).suffix.lower()
    raw = _read_all_bytes(value)

    if suffix == ".pdf":
        if not raw.startswith(b"%PDF-"):
            raise ValidationError("File is not a valid PDF.", code="invalid_content")
        try:
            reader = PdfReader(io.BytesIO(raw), strict=True)
            page_count = len(reader.pages)
        except (PyPdfError, ValueError, OSError):
            raise ValidationError("File is not a valid PDF.", code="invalid_content")
        if page_count < 1:
            raise ValidationError("File is not a valid PDF.", code="invalid_content")
        return

    if suffix == ".docx":
        if raw[:4] != b"PK\x03\x04":
            raise ValidationError("File is not a valid DOCX.", code="invalid_content")
        try:
            with zipfile.ZipFile(io.BytesIO(raw)) as archive:
                infos = archive.infolist()
                if sum(info.file_size for info in infos) > MAX_DOCX_UNCOMPRESSED_SIZE:
                    raise ValidationError("File is not a valid DOCX.", code="invalid_content")
                names = {info.filename for info in infos}
                if "[Content_Types].xml" not in names or "word/document.xml" not in names:
                    raise ValidationError("File is not a valid DOCX.", code="invalid_content")
                for info in infos:
                    if info.filename.lower().endswith((".xml", ".rels")):
                        DefusedET.fromstring(archive.read(info.filename))
        except (zipfile.BadZipFile, DefusedXmlException, DefusedET.ParseError, UnicodeDecodeError, OSError):
            raise ValidationError("File is not a valid DOCX.", code="invalid_content")
