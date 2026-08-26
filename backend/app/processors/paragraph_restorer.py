import re

from app.processors.base_processor import BaseProcessor


class ParagraphRestorer(BaseProcessor):

    def process(self, text: str) -> str:

        paragraphs = []

        for paragraph in text.split("\n\n"):

            paragraph = paragraph.strip()

            if paragraph:
                paragraphs.append(paragraph)

        return "\n\n".join(paragraphs)