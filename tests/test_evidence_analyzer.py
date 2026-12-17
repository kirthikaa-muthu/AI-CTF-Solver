from app.validation.evidence_analyzer import analyze_evidence


def test_extract_url():
    result = analyze_evidence(
        "Investigate this website: https://example.com/login"
    )

    assert result["status"] == "evidence_found"
    assert any(
        item["type"] == "URL"
        for item in result["evidence_found"]
    )


def test_extract_valid_ipv4():
    result = analyze_evidence(
        "The server IP is 192.168.1.10"
    )

    assert any(
        item["value"] == "192.168.1.10"
        for item in result["evidence_found"]
    )


def test_ignore_invalid_ipv4():
    result = analyze_evidence(
        "The server IP is 999.168.1.10"
    )

    assert not any(
        item["type"] == "IPv4 Address"
        for item in result["evidence_found"]
    )


def test_extract_hashes():
    description = (
        "MD5: d41d8cd98f00b204e9800998ecf8427e "
        "SHA1: da39a3ee5e6b4b0d3255bfef95601890afd80709 "
        "SHA256: e3b0c44298fc1c149afbf4c8996fb924"
        "27ae41e4649b934ca495991b7852b855"
    )

    result = analyze_evidence(description)

    detected_types = [
        item["type"] for item in result["evidence_found"]
    ]

    assert "MD5 Hash" in detected_types
    assert "SHA1 Hash" in detected_types
    assert "SHA256 Hash" in detected_types


def test_extract_filename():
    result = analyze_evidence(
        "Analyse the provided capture.pcap file."
    )

    assert any(
        item["value"] == "capture.pcap"
        for item in result["evidence_found"]
    )


def test_no_evidence_found():
    result = analyze_evidence(
        "Find the hidden secret in this challenge."
    )

    assert result["status"] == "no_evidence"
    assert result["evidence_found"] == []


def test_empty_description():
    result = analyze_evidence("")

    assert result["status"] == "invalid"


def test_none_description():
    result = analyze_evidence(None)

    assert result["status"] == "invalid"
