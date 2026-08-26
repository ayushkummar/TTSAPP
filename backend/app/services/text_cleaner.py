import re

def clean_text(text: str) -> str:
    """
    Clean the extracted text by removing unwanted characters and normalizing spacing.
    """
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\s+([.,;:!?])", r"\1", text)
    text = re.sub(r"([.,;:!?])(?=[^\s\n])", r"\1 ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r" +\n", "\n", text)
    text = re.sub(r"[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]+", " ", text)
    text = re.sub(r" {2,}", " ", text)
    return text.strip()