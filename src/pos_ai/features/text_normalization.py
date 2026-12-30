import unicodedata
import re
import string

MYANMAR_DIGITS = str.maketrans("၀၁၂၃၄၅၆၇၈၉","0123456789")

ENGLISH_CASE = str.maketrans(
    string.ascii_uppercase,
    string.ascii_lowercase
)

WHITESPACE_PATTERN = re.compile(
    r"[\t-\r \u0085\u00a0\u1680"
    r"\u2000-\u200a\u2028\u2029"
    r"\u202f\u205f\u3000]+"
)

UNIT_PATTERN = re.compile(
    r"(^|[^a-z0-9])"
    r"([0-9]+(?:\.[0-9]+)?)"
    r" *(kg|mg|ml|g|l)"
    r"(?![a-z0-9])"
)

def normalize_unicode(text):
    return unicodedata.normalize("NFC", text)

def normalize_case(text):
    return text.translate(ENGLISH_CASE)

def normalize_digits(text: str) -> str:
    return text.translate(MYANMAR_DIGITS)

def normalize_whitespace(text: str) -> str:
    return WHITESPACE_PATTERN.sub(" ", text).strip(" ")

def normalize_units(text: str) -> str:
    return UNIT_PATTERN.sub(r"\1\2 \3", text)

def normalize_text(text: str) -> str:
    """Normalize product text for offline POS search."""

    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    text = normalize_unicode(text)
    text = normalize_case(text)
    text = normalize_digits(text)
    text = normalize_whitespace(text)
    text = normalize_units(text)

    return text
