
from app.safety.scope_policy import (
    IN_SCOPE,
    OUT_OF_SCOPE,
    AMBIGUOUS,
    OUT_OF_SCOPE_MESSAGE,
    AMBIGUOUS_MESSAGE
)


def handle_scope_result(scope_result: str) -> dict:
    """
    Convert a scope validation result into a response.
    """

    if scope_result == IN_SCOPE:
        return {
            "status": IN_SCOPE,
            "message": "Your request appears to be related to a CTF challenge. Proceeding to analysis."
        }

    elif scope_result == OUT_OF_SCOPE:
        return {
            "status": OUT_OF_SCOPE,
            "message": OUT_OF_SCOPE_MESSAGE
        }

    elif scope_result == AMBIGUOUS:
        return {
            "status": AMBIGUOUS,
            "message": AMBIGUOUS_MESSAGE
        }

    else:
        return {
            "status": AMBIGUOUS,
            "message": AMBIGUOUS_MESSAGE
        }
