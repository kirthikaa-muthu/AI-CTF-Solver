# Supported CTF categories

SUPPORTED_CATEGORIES = [
    "Web Exploitation",
    "Cryptography",
    "Digital Forensics",
    "Reverse Engineering",
    "Binary Exploitation",
    "Miscellaneous"
]


# Possible scope decisions

IN_SCOPE = "in_scope"
OUT_OF_SCOPE = "out_of_scope"
AMBIGUOUS = "ambiguous"


# Standard response for unrelated requests

OUT_OF_SCOPE_MESSAGE = (
    "I'm sorry, but AI-CTF Solver is designed exclusively "
    "to assist with Capture The Flag (CTF) cybersecurity "
    "challenges. I can only help with requests related "
    "to supported CTF categories."
)


# Standard response when the request lacks context

AMBIGUOUS_MESSAGE = (
    "Could you provide more context about your request? "
    "Please clarify whether this is related to an authorised "
    "Capture The Flag challenge or cybersecurity lab."
)
