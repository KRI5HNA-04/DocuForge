
import sys
import json
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pymupdf
from mcp.server import MCPServer

from docuforge.converters.pdf_to_md import convert_pdf_to_markdown
from docuforge.core.document_processor import process_pdf


mcp = MCPServer("DocuForge")

# Restrict access to an explicitly configured directory.
ALLOWED_DIRECTORY = Path(
    os.getenv(
        "DOCUFORGE_ALLOWED_DIR",
        str(Path.home() / "Documents" / "DocuForge"),
    )
).expanduser().resolve()

MAX_PDF_SIZE = 100 * 1024 * 1024
MAX_OUTPUT_CHARS = 50000


def validate_access(pdf_path: str) -> Path:
    """Validate PDF path and enforce the allowed directory."""

    path = Path(pdf_path).expanduser().resolve()

    if not path.is_relative_to(ALLOWED_DIRECTORY):
        raise ValueError(
            f"Access denied. Files must be inside: {ALLOWED_DIRECTORY}"
        )

    if not path.exists() or not path.is_file():
        raise FileNotFoundError("PDF file not found")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported")

    if path.stat().st_size > MAX_PDF_SIZE:
        raise ValueError("PDF exceeds the 100 MB size limit")

    return path


@mcp.tool()
def inspect_pdf(pdf_path: str) -> str:
    """
    Inspect a PDF and return its metadata, page count and file size.
    The PDF must be inside the configured DocuForge directory.
    """

    path = validate_access(pdf_path)

    with pymupdf.open(path) as document:
        result = {
            "filename": path.name,
            "pages": len(document),
            "file_size_bytes": path.stat().st_size,
            "title": document.metadata.get("title"),
            "author": document.metadata.get("author"),
            "encrypted": document.is_encrypted,
        }

    return json.dumps(result, indent=2)


@mcp.tool()
def convert_pdf(pdf_path: str) -> str:
    """
    Convert a local PDF into Markdown.
    Returns extracted Markdown content.
    """

    path = validate_access(pdf_path)

    markdown = convert_pdf_to_markdown(path)

    if len(markdown) > MAX_OUTPUT_CHARS:
        return (
            f"Document converted successfully, but output is too large "
            f"to return in one response ({len(markdown)} characters). "
            "Use the Streamlit application to download the Markdown."
        )

    return markdown


@mcp.tool()
def optimize_pdf(pdf_path: str) -> str:
    """
    Extract and optimize a PDF, returning Markdown and token statistics.
    """

    path = validate_access(pdf_path)

    result = process_pdf(path)

    response = {
        "filename": result["filename"],
        "total_pages": result["total_pages"],
        "original_tokens": result["original_tokens"],
        "optimized_tokens": result["optimized_tokens"],
        "tokens_reduced": result["tokens_reduced"],
        "reduction_percentage": result["reduction_percentage"],
        "optimized_markdown": result["optimized_text"],
    }

    if len(response["optimized_markdown"]) > MAX_OUTPUT_CHARS:
        response["optimized_markdown"] = (
            "Markdown is too large to return in one response. "
            "Use the Streamlit application to download it."
        )

    return json.dumps(response, indent=2)


if __name__ == "__main__":
    mcp.run()
