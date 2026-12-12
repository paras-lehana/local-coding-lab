"""Public retry timing for the Lantern service."""


def retry_delay_ms(attempt: int) -> int:
    """Return the delay for a validated zero-based attempt."""
    if type(attempt) is not int:
        raise TypeError("attempt must be an integer")
    if attempt < 0:
        raise ValueError("attempt must be nonnegative")
    if attempt >= 5:
        return 2000
    return min(2000, 100 * 2**attempt)
