import re


DEFAULT_FLAG_PATTERNS = [
    r"CTF\{[^{}\s]+\}",
    r"FLAG\{[^{}\s]+\}",
    r"picoCTF\{[^{}\s]+\}",
    r"HTB\{[^{}\s]+\}",
    r"THM\{[^{}\s]+\}"
]


def validate_flag(flag: str, patterns=None) -> dict:
    """
    Check whether a possible flag matches a recognised format.

    A format match does not confirm that the flag is correct.
    """

    if not isinstance(flag, str) or not flag.strip():
        return {
            "status": "invalid",
            "is_valid_format": False,
            "message": "No valid flag input provided."
        }

    selected_patterns = patterns or DEFAULT_FLAG_PATTERNS

    for pattern in selected_patterns:
        if re.fullmatch(pattern, flag.strip(), re.IGNORECASE):
            return {
                "status": "format_matched",
                "is_valid_format": True,
                "message": (
                    "The flag matches a recognised format. "
                    "Its correctness has not been verified."
                )
            }

    return {
        "status": "format_not_recognised",
        "is_valid_format": False,
        "message": (
            "The flag does not match the currently supported "
            "formats. The challenge may use a different format."
        )
    }
