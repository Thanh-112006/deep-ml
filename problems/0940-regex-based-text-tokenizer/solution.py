import re
import string

def tokenize_text(text: str) -> list:
    """
    Split raw text into tokens using regex-based splitting on whitespace
    and punctuation. Returns a list of non-empty stripped tokens.
    """
    # pattern = rf"\s+|([{re.escape(string.punctuation)}]+)"
    # raw_tokens = re.split(pattern, text)
    # return [token.strip() for token in raw_tokens if token and token.strip()]
    # # Nhặt ra: (một chuỗi chữ/số \w+) HOẶC (một cụm ký tự không phải chữ/số và không phải dấu cách [^\w\s]+)
    return re.findall(r"\w+|[^\w\s]+", text)