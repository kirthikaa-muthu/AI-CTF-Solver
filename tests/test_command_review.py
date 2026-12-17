import pytest

from app.workflow.command_review import (
    create_command_review,
    review_command,
    PENDING,
    APPROVED,
    REJECTED
)


def test_create_command_review():
    review = create_command_review("nmap -sV 192.168.1.10")

    assert review["command"] == "nmap -sV 192.168.1.10"
    assert review["status"] == PENDING


def test_approve_command():
    review = create_command_review("whoami")

    result = review_command(review, APPROVED)

    assert result["status"] == APPROVED


def test_reject_command():
    review = create_command_review("whoami")

    result = review_command(review, REJECTED)

    assert result["status"] == REJECTED


def test_original_review_unchanged():
    review = create_command_review("whoami")

    review_command(review, APPROVED)

    assert review["status"] == PENDING


def test_invalid_command():
    with pytest.raises(ValueError):
        create_command_review("")


def test_invalid_decision():
    review = create_command_review("whoami")

    with pytest.raises(ValueError):
        review_command(review, "maybe")


def test_cannot_review_twice():
    review = create_command_review("whoami")

    approved = review_command(review, APPROVED)

    with pytest.raises(ValueError):
        review_command(approved, REJECTED)
