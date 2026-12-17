from app.ai.prompt_builder import build_analysis_prompt


def test_prompt_contains_challenge_description():
    prompt = build_analysis_prompt(
        "Analyse this PCAP file",
        "Digital Forensics"
    )

    assert "Analyse this PCAP file" in prompt


def test_prompt_contains_category():
    prompt = build_analysis_prompt(
        "Decrypt an encrypted message",
        "Cryptography"
    )

    assert "Cryptography" in prompt


def test_prompt_contains_response_sections():
    prompt = build_analysis_prompt(
        "Find the hidden flag",
        "Miscellaneous"
    )

    assert "Challenge Summary" in prompt
    assert "Analysis" in prompt
    assert "Recommended Tools" in prompt
    assert "Suggested Steps" in prompt
    assert "Evidence" in prompt
    assert "Possible Flag" in prompt
    assert "Confidence Level" in prompt


def test_prompt_includes_safety_instructions():
    prompt = build_analysis_prompt(
        "Investigate a web challenge",
        "Web Exploitation"
    )

    assert "Never invent evidence" in prompt
    assert "Never execute commands automatically" in prompt


def test_prompt_is_not_empty():
    prompt = build_analysis_prompt(
        "Analyse this challenge",
        "Reverse Engineering"
    )

    assert prompt.strip() != ""
