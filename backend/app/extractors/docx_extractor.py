from docx import Document

from app.extractors.base_extractor import BaseExtractor


class DocxExtractor(BaseExtractor):

    def extract(self, file_path: str) -> str:

        doc = Document(file_path)

        paragraphs = []

        for paragraph in doc.paragraphs:

            if paragraph.text.strip():
                paragraphs.append(paragraph.text)

        return "\n".join(paragraphs)