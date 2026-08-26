import re

from app.processors.base_processor import BaseProcessor


class SentenceRestorer(BaseProcessor):
    """
    Attempts to restore broken OCR sentences.
    """

    def process(self, text: str) -> str:

        # Join words broken by newline
        text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)

        # Join wrapped lines inside paragraphs, but preserve paragraph breaks
        text = re.sub(r"(?<![.!?])\n(?!\n)", " ", text)

        # Normalize punctuation spacing
        text = re.sub(r"([.!?])\s+", r"\1 ", text)

        return text.strip()