
from docuforge.optimizer.whitespace import normalize_whitespace
from docuforge.optimizer.headers_footers import (
    remove_repeated_headers_footers,
)
from docuforge.analytics.tokenizer import (
    estimate_tokens,
    compare_token_counts,
)


def optimize_document(pages: list[str]) -> dict:
    """
    Optimize extracted document pages and calculate
    character and token statistics.
    """

    original_text = "\n\n".join(pages)

    cleaned_pages = remove_repeated_headers_footers(pages)

    optimized_pages = [
        normalize_whitespace(page)
        for page in cleaned_pages
    ]

    optimized_text = "\n\n".join(optimized_pages)

    token_stats = compare_token_counts(
        original_text,
        optimized_text,
    )

    return {
        "pages": optimized_pages,
        "original_text": original_text,
        "optimized_text": optimized_text,
        "original_characters": len(original_text),
        "optimized_characters": len(optimized_text),
        "characters_reduced": (
            len(original_text) - len(optimized_text)
        ),
        **token_stats,
    }
