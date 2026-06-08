def safe_lower(value) -> str:
    """
    Safely convert any value to lowercase string.
    """
    if value is None:
        return ""
    return str(value).strip().lower()


def safe_float(value, default: float = 0.0) -> float:
    """
    Safely convert a value to float.
    """
    try:
        return float(value)
    except (TypeError, ValueError):
        return default