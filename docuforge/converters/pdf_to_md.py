
from pathlib import Path
import pymupdf4llm


def convert_pdf_to_markdown(pdf_path: Path) -> str:
    """
    Convert a PDF document into Markdown.
    """
    if not pdf_path.exists():
        raise FileNotFoundError("PDF file does not exist")

    if not pdf_path.is_file():
        raise ValueError("Provided path is not a file")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported")

    markdown = pymupdf4llm.to_markdown(str(pdf_path))

    if not markdown.strip():
        raise ValueError("No extractable content found")

    return markdown


def extract_pdf_pages(pdf_path: Path) -> list[str]:
    """
    Extract individual PDF pages as Markdown.

    Keeping pages separate allows the optimizer to detect
    recurring headers and footers.
    """
    if not pdf_path.exists() or not pdf_path.is_file():
        raise FileNotFoundError("PDF file does not exist")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported")

    pages = pymupdf4llm.to_markdown(
        str(pdf_path),
        page_chunks=True,
    )

    extracted_pages = [
        page["text"]
        for page in pages
        if page.get("text", "").strip()
    ]

    if not extracted_pages:
        raise ValueError("No extractable content found")

    return extracted_pages
