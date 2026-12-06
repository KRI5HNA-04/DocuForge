
from pathlib import Path

from docuforge.converters.pdf_to_md import extract_pdf_pages
from docuforge.optimizer.pipeline import optimize_document


def process_pdf(pdf_path: Path) -> dict:
    """
    Extract, optimize, and analyze a PDF document.
    """

    pages = extract_pdf_pages(pdf_path)

    result = optimize_document(pages)

    return {
        "filename": pdf_path.name,
        "total_pages": len(pages),
        **result,
    }
