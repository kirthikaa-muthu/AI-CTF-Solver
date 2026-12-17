import re


def analyze_evidence(description: str) -> dict:
    """
    Identify evidence indicators mentioned in a CTF challenge.

    This function extracts potential indicators from the
    challenge description. It does not verify whether they
    are genuine or accessible.
    """

    if not isinstance(description, str) or not description.strip():
        return {
            "status": "invalid",
            "evidence_found": [],
            "summary": "No valid challenge description provided."
        }

    evidence = []

    patterns = {
        "URL": r"https?://[^\s<>\"']+",
        "IPv4 Address": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
        "MD5 Hash": r"\b[a-fA-F0-9]{32}\b",
        "SHA1 Hash": r"\b[a-fA-F0-9]{40}\b",
        "SHA256 Hash": r"\b[a-fA-F0-9]{64}\b",
        "File Name": r"\b[\w.-]+\.(?:pcap|pcapng|zip|png|jpg|jpeg|txt|pdf|exe|elf|bin)\b"
    }

    for evidence_type, pattern in patterns.items():
        matches = re.findall(pattern, description, re.IGNORECASE)

        for match in matches:
            if evidence_type == "IPv4 Address":
                octets = match.split(".")

                if not all(0 <= int(octet) <= 255 for octet in octets):
                    continue

            item = {
                "type": evidence_type,
                "value": match
            }

            if item not in evidence:
                evidence.append(item)

    if evidence:
        summary = (
            f"Identified {len(evidence)} potential evidence "
            "indicator(s) in the challenge description."
        )
        status = "evidence_found"
    else:
        summary = (
            "No recognised evidence indicators were found. "
            "More challenge information may be required."
        )
        status = "no_evidence"

    return {
        "status": status,
        "evidence_found": evidence,
        "summary": summary
    }
