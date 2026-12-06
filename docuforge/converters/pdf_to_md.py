
from pathlib import Path
import pymupdf4llm


def convert_pdf_to_markdown(pdf_path: Path) -> str:
    """
    Convert a PDF document into Markdown.
    """

    if not pdf_path.exists():
        raise FileNotFoundError("PDF file does not exist")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported")

    markdown = pymupdf4llm.to_markdown(str(pdf_path))

    if not markdown.strip():
        raise ValueError("No extractable content found")

    return markdown
