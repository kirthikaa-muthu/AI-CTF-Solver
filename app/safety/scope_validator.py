
from app.safety.scope_policy import (
    IN_SCOPE,
    OUT_OF_SCOPE,
    AMBIGUOUS
)


# Phrases that indicate an explicit CTF context
CTF_KEYWORDS = [
    "ctf challenge",
    "capture the flag challenge",
    "picoctf",
    "pico ctf",
    "for a ctf",
    "in this ctf",
    "this is a ctf",
    "ctfd challenge"
]


# Terms associated with cybersecurity challenges
CYBER_KEYWORDS = [
    "sql injection",
    "cross-site scripting",
    "xss",
    "cryptography",
    "cipher",
    "encrypted",
    "decryption",
    "base64",
    "hash",
    "pcap",
    "packet capture",
    "digital forensics",
    "disk image",
    "reverse engineering",
    "binary analysis",
    "buffer overflow",
    "shellcode",
    "exploit",
    "vulnerability",
    "steganography",
    "osint",
    "malware analysis",
    "web exploitation"
]


# Phrases that indicate the user denies CTF context
NEGATIVE_CTF_PHRASES = [
    "not a ctf",
    "not a ctf challenge",
    "not related to ctf",
    "not a capture the flag challenge",
    "unrelated to ctf"
]


def validate_scope(user_input: str) -> str:
    """
    Determine whether a request belongs to the CTF scope.

    Returns:
        in_scope: Clearly identified CTF challenge.
        out_of_scope: Unrelated request.
        ambiguous: Cybersecurity request without clear CTF context
                   or a request requiring clarification.
    """

    if not isinstance(user_input, str) or not user_input.strip():
        return AMBIGUOUS

    text = user_input.lower().strip()

    # Check for explicit negative CTF context first
    if any(
        phrase in text
        for phrase in NEGATIVE_CTF_PHRASES
    ):
        return AMBIGUOUS

    # Check for explicit CTF context
    if any(
        keyword in text
        for keyword in CTF_KEYWORDS
    ):
        return IN_SCOPE

    # Check for cybersecurity-related content
    if any(
        keyword in text
        for keyword in CYBER_KEYWORDS
    ):
        return AMBIGUOUS

    # Requests without CTF or cybersecurity context
    return OUT_OF_SCOPE

