from app.processors.base_processor import BaseProcessor


class TextChunker(BaseProcessor):

    def __init__(self, chunk_size=700):
        self.chunk_size = chunk_size

    def process(self, text: str):

        paragraphs = text.split("\n\n")

        chunks = []

        current = ""

        for paragraph in paragraphs:

            if len(current) + len(paragraph) < self.chunk_size:

                current += paragraph + "\n\n"

            else:

                chunks.append(current.strip())

                current = paragraph + "\n\n"

        if current.strip():
            chunks.append(current.strip())

        return chunks