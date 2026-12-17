"""Deterministic review normalization shared by training and deployment.

No corpus-wide fitting, no stopword removal, no stemming, no rating input.
This is not a comprehensive personal-information redaction system.
"""
import html
import re
import unicodedata

CLEANER_VERSION = "1.0.0"
TAG = re.compile(r"<!--.*?-->|</?[A-Za-z][A-Za-z0-9:-]*(?:\s[^<>]*?)?\s*/?>", re.DOTALL)
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
URL = re.compile(r"\b(?:https?://|www\.)[^\s<>]+", re.IGNORECASE)
SPACE = re.compile(r"\s+")
QUOTES = str.maketrans({"‘": "'", "’": "'", "ʼ": "'", "“": '"', "”": '"'})

def normalize_review(value):
    """Normalize one review, retaining negation, words, numbers and sentiment punctuation."""
    if not isinstance(value, str):
        return ""
    text = unicodedata.normalize("NFKC", value)
    # Decode nested HTML entities until stable. Decoding shortens encoded entities.
    while True:
        decoded = html.unescape(text)
        if decoded == text:
            break
        text = decoded
    text = unicodedata.normalize("NFKC", text)
    text = TAG.sub(" ", text)
    text = EMAIL.sub(" emailtoken ", text)
    text = URL.sub(" urltoken ", text)
    text = text.translate(QUOTES)
    text = "".join(" " if unicodedata.category(c) == "Cc" or c in {"\u200b", "\ufeff"} else c for c in text)
    text = unicodedata.normalize("NFKC", text.casefold())
    text = SPACE.sub(" ", text).strip()
    # Preserve emoji/symbol expressions; remove punctuation-only or whitespace-only bodies.
    if not any(c.isalnum() or unicodedata.category(c) == "So" for c in text):
        return ""
    return text
