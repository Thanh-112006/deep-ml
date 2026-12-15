import re
import string

def tokenize_text(text: str) -> list:
    """
    Split raw text into tokens using regex-based splitting on whitespace
    and punctuation. Returns a list of non-empty stripped tokens.
    """
    pattern = rf"\s+|([{re.escape(string.punctuation)}]+)"
    raw_tokens = re.split(pattern, text)
    return [token.strip() for token in raw_tokens if token and token.strip()]