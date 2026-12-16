from app.classifier.category_classifier import classify_challenge


def test_web_exploitation():
    result = classify_challenge(
        "Find SQL injection and XSS vulnerabilities in this login page"
    )
    assert result["category"] == "Web Exploitation"


def test_cryptography():
    result = classify_challenge(
        "Decrypt this encrypted RSA cipher"
    )
    assert result["category"] == "Cryptography"


def test_digital_forensics():
    result = classify_challenge(
        "Analyse this PCAP file using Wireshark"
    )
    assert result["category"] == "Digital Forensics"


def test_reverse_engineering():
    result = classify_challenge(
        "Analyse this executable using Ghidra and disassembly"
    )
    assert result["category"] == "Reverse Engineering"


def test_binary_exploitation():
    result = classify_challenge(
        "Exploit a buffer overflow using shellcode and pwntools"
    )
    assert result["category"] == "Binary Exploitation"


def test_miscellaneous():
    result = classify_challenge(
        "Find the hidden message using steganography"
    )
    assert result["category"] == "Miscellaneous"


def test_case_insensitive():
    result = classify_challenge(
        "SOLVE THIS SQL INJECTION CHALLENGE"
    )
    assert result["category"] == "Web Exploitation"


def test_unknown_description():
    result = classify_challenge(
        "Help me solve this general programming question"
    )
    assert result["category"] == "Unknown"


def test_empty_description():
    result = classify_challenge("")
    assert result["category"] == "Unknown"


def test_ambiguous_description():
    result = classify_challenge(
        "Analyse a PCAP file using Wireshark and decrypt an encrypted message using RSA"
    )
    assert result["category"] == "Ambiguous"
