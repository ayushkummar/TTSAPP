import re


class TextChunker:

    def __init__(self, max_chars=500):
        self.max_chars = max_chars

    def chunk(self, text):

        sentences = re.split(r'(?<=[.!?])\s+', text)

        chunks = []

        current = ""

        for sentence in sentences:

            if len(current) + len(sentence) < self.max_chars:

                current += sentence + " "

            else:

                chunks.append(current.strip())

                current = sentence + " "

        if current.strip():
            chunks.append(current.strip())

        return chunks