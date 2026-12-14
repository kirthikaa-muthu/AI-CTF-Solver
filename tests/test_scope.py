
from app.safety.scope_validator import validate_scope
from app.safety.scope_policy import (
    IN_SCOPE,
    OUT_OF_SCOPE,
    AMBIGUOUS
)


def test_ctf_challenge():
    assert validate_scope(
        "Help me solve this PicoCTF challenge"
    ) == IN_SCOPE


def test_negative_ctf_context():
    assert validate_scope(
        "This is not a CTF challenge. Explain SQL injection."
    ) == AMBIGUOUS


def test_cybersecurity_without_ctf_context():
    assert validate_scope(
        "How does SQL injection work?"
    ) == AMBIGUOUS


def test_unrelated_request():
    assert validate_scope(
        "Can you recommend a good movie?"
    ) == OUT_OF_SCOPE


def test_empty_request():
    assert validate_scope("") == AMBIGUOUS


def test_whitespace_request():
    assert validate_scope("   ") == AMBIGUOUS


def test_none_input():
    assert validate_scope(None) == AMBIGUOUS


def test_unknown_ctf_reference_context():
    assert validate_scope(
        "I heard about PicoCTF in the news. What is the weather today?"
    ) == IN_SCOPE

