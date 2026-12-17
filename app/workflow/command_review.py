PENDING = "pending"
APPROVED = "approved"
REJECTED = "rejected"


def create_command_review(command: str) -> dict:
    """
    Create a command review request.

    Commands remain pending until the user makes
    an explicit approval decision.
    """

    if not isinstance(command, str) or not command.strip():
        raise ValueError("A valid command is required.")

    return {
        "command": command.strip(),
        "status": PENDING
    }


def review_command(review: dict, decision: str) -> dict:
    """
    Update the approval status of a suggested command.

    This function records the user's decision.
    It does not execute the command.
    """

    if not isinstance(review, dict):
        raise ValueError("Invalid command review.")

    if not isinstance(decision, str):
        raise ValueError("Invalid approval decision.")

    if review.get("status") != PENDING:
        raise ValueError("This command has already been reviewed.")

    if decision not in [APPROVED, REJECTED]:
        raise ValueError("Decision must be approved or rejected.")

    updated_review = review.copy()
    updated_review["status"] = decision

    return updated_review
