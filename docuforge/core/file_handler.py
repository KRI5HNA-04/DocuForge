
from pathlib import Path


def validate_pdf(filename: str, content: bytes) -> None:
    if not filename.lower().endswith(".pdf"):
        raise ValueError("Only PDF files are supported")

    if not content.startswith(b"%PDF-"):
        raise ValueError("Invalid PDF file")


def get_output_filename(filename: str) -> str:
    return f"{Path(filename).stem}.md"
