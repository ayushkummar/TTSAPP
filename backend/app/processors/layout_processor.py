import re

from app.processors.base_processor import BaseProcessor


class LayoutProcessor(BaseProcessor):
    """
    Cleans OCR layout artifacts.
    """

    def process(self, text: str) -> str:

        # Normalize line endings
        text = text.replace("\r\n", "\n")

        # Tabs → space
        text = text.replace("\t", " ")

        # Remove multiple spaces
        text = re.sub(r"[ ]{2,}", " ", text)

        # Remove trailing spaces
        text = re.sub(r" +\n", "\n", text)

        # Collapse many blank lines
        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()