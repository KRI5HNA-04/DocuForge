
import re


def normalize_whitespace(text: str) -> str:
    """
    Normalize unnecessary whitespace while preserving
    Markdown structure.
    """
    if not text:
        return ""

    # Normalize Windows and old Mac line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove trailing spaces from each line
    lines = [line.rstrip() for line in text.split("\n")]

    text = "\n".join(lines)

    # Replace 3 or more consecutive blank lines with 2
    text = re.sub(r"\n{4,}", "\n\n\n", text)

    # Remove leading and trailing whitespace
    return text.strip()
