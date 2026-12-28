"""Read a bounded PDF in memory and validate user-entered text."""
from io import BytesIO
MAX_TEXT = 80_000
MAX_PDF = 8 * 1024 * 1024

def clean_text(text: str, label: str) -> str:
    text = text.strip()
    if not text:
        raise ValueError(f"Enter {label}.")
    if len(text) > MAX_TEXT:
        raise ValueError(f"{label.capitalize()} exceeds {MAX_TEXT:,} characters.")
    return text

def read_resume_pdf(content: bytes) -> str:
    from pypdf import PdfReader
    if not content or len(content) > MAX_PDF or not content.startswith(b"%PDF-"):
        raise ValueError("Choose a valid PDF smaller than 8 MB.")
    try:
        reader = PdfReader(BytesIO(content))
        if reader.is_encrypted:
            raise ValueError("Encrypted PDFs are unsupported.")
        if len(reader.pages) > 30:
            raise ValueError("Resume PDF exceeds 30 pages.")
        return clean_text("\n".join(page.extract_text() or "" for page in reader.pages), "readable resume text (scanned PDFs need OCR)")
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError("Unable to extract text from this PDF.") from exc
