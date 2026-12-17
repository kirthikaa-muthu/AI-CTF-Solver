import pytest

from app.validation.flag_validator import validate_flag


@pytest.mark.parametrize(
    "flag",
    [
        "CTF{test_flag}",
        "FLAG{hello_world}",
        "picoCTF{example123}",
        "HTB{test123}",
        "THM{sample_flag}"
    ]
)
def test_recognised_flag_formats(flag):
    result = validate_flag(flag)

    assert result["status"] == "format_matched"
    assert result["is_valid_format"] is True


def test_unrecognised_flag_format():
    result = validate_flag("UNKNOWN{test123}")

    assert result["status"] == "format_not_recognised"
    assert result["is_valid_format"] is False


def test_empty_flag():
    result = validate_flag("")

    assert result["status"] == "invalid"


def test_none_flag():
    result = validate_flag(None)

    assert result["status"] == "invalid"


def test_flag_with_spaces():
    result = validate_flag("CTF{test flag}")

    assert result["status"] == "format_not_recognised"


def test_flag_correctness_is_not_claimed():
    result = validate_flag("CTF{test_flag}")

    assert "not been verified" in result["message"]
