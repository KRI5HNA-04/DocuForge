
import re
from collections import Counter


def remove_repeated_headers_footers(
    pages: list[str],
    threshold: float = 0.6,
) -> list[str]:
    """
    Remove lines repeated across multiple pages.

    A line is considered a repeated header/footer candidate
    if it appears on at least `threshold` proportion of pages.

    Only the first two and last two non-empty lines of each
    page are considered.
    """
    if not pages:
        return []

    if not 0 < threshold <= 1:
        raise ValueError("threshold must be greater than 0 and at most 1")

    candidates = Counter()

    for page in pages:
        lines = [line.strip() for line in page.splitlines() if line.strip()]

        boundary_lines = set(lines[:2] + lines[-2:])

        for line in boundary_lines:
            candidates[line] += 1

    minimum_occurrences = len(pages) * threshold

    repeated_lines = {
        line
        for line, count in candidates.items()
        if count >= minimum_occurrences
    }

    cleaned_pages = []

    for page in pages:
        cleaned_lines = []

        for line in page.splitlines():
            normalized = line.strip()

            if normalized in repeated_lines:
                continue

            cleaned_lines.append(line)

        cleaned_pages.append("\n".join(cleaned_lines).strip())

    return cleaned_pages
