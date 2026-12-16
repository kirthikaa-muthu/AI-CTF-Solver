# Supported CTF categories

CTF_CATEGORIES = [
    "Web Exploitation",
    "Cryptography",
    "Digital Forensics",
    "Reverse Engineering",
    "Binary Exploitation",
    "Miscellaneous"
]
# Keywords associated with each CTF category

CATEGORY_KEYWORDS = {
    "Web Exploitation": [
        "sql injection",
        "xss",
        "cross-site scripting",
        "csrf",
        "web application",
        "login page",
        "cookie",
        "http request"
    ],

    "Cryptography": [
        "cipher",
        "encryption",
        "decryption",
        "encrypted",
        "rsa",
        "aes",
        "hash",
        "frequency analysis",
        "base64"
    ],

    "Digital Forensics": [
        "pcap",
        "packet capture",
        "memory dump",
        "disk image",
        "file recovery",
        "metadata",
        "forensics",
        "wireshark"
    ],

    "Reverse Engineering": [
        "reverse engineering",
        "ghidra",
        "ida",
        "disassembly",
        "decompilation",
        "executable",
        "binary analysis"
    ],

    "Binary Exploitation": [
        "buffer overflow",
        "stack overflow",
        "memory corruption",
        "rop",
        "shellcode",
        "format string",
        "pwntools"
    ],

    "Miscellaneous": [
        "steganography",
        "hidden message",
        "osint",
        "programming puzzle",
        "brainfuck",
        "esoteric language"
    ]
}
def classify_challenge(description: str) -> dict:
    """
    Classify a CTF challenge based on matching keywords.
    """

    if not isinstance(description, str) or not description.strip():
        return {
            "category": "Unknown",
            "confidence": "none",
            "matched_keywords": [],
            "scores": {}
        }

    text = description.lower()

    scores = {}
    matched_keywords = {}

    # Check every category for matching keywords
    for category, keywords in CATEGORY_KEYWORDS.items():

        matches = [
            keyword for keyword in keywords
            if keyword in text
        ]

        scores[category] = len(matches)
        matched_keywords[category] = matches

    # Find the highest category score
    highest_score = max(scores.values())

    # No relevant keywords found
    if highest_score == 0:
        return {
            "category": "Unknown",
            "confidence": "none",
            "matched_keywords": [],
            "scores": scores
        }

    # Find all categories with the highest score
    top_categories = [
        category for category, score in scores.items()
        if score == highest_score
    ]

    # Handle ties between categories
    if len(top_categories) > 1:
        return {
            "category": "Ambiguous",
            "confidence": "low",
            "matched_keywords": [],
            "scores": scores
        }

    selected_category = top_categories[0]

    # Determine confidence
    if highest_score >= 3:
        confidence = "high"
    elif highest_score == 2:
        confidence = "medium"
    else:
        confidence = "low"

    return {
        "category": selected_category,
        "confidence": confidence,
        "matched_keywords": matched_keywords[selected_category],
        "scores": scores
    }
