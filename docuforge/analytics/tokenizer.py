
import tiktoken


def estimate_tokens(text: str, encoding_name: str = "cl100k_base") -> int:
    """
    Estimate the number of tokens in a text string.

    Uses a local tokenizer. This is an estimate for models
    that use the selected encoding, not an exact Claude or
    Gemini token count.
    """
    if not text:
        return 0

    encoding = tiktoken.get_encoding(encoding_name)
    return len(encoding.encode(text))


def compare_token_counts(original: str, optimized: str) -> dict:
    """Compare token counts before and after optimization."""

    original_tokens = estimate_tokens(original)
    optimized_tokens = estimate_tokens(optimized)

    reduction = original_tokens - optimized_tokens

    percentage = (
        (reduction / original_tokens) * 100
        if original_tokens > 0
        else 0
    )

    return {
        "original_tokens": original_tokens,
        "optimized_tokens": optimized_tokens,
        "tokens_reduced": reduction,
        "reduction_percentage": round(percentage, 2),
    }
