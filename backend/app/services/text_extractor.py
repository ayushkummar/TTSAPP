# app/services/text_extractor.py

from app.services.document_analyzer import DocumentAnalyzer
from app.processors.pipeline import ProcessingPipeline

from app.extractors.pdf_extractor import PDFExtractor
from app.extractors.scanned_pdf_extractor import ScannedPDFExtractor
from app.extractors.image_extractor import ImageExtractor
from app.extractors.docx_extractor import DocxExtractor
from app.extractors.txt_extractor import TxtExtractor


class TextExtractor:
    """
    Coordinates document analysis and delegates extraction
    to the appropriate extractor.
    """

    def __init__(self):
        self.analyzer = DocumentAnalyzer()
        self.pipeline = ProcessingPipeline()

        self.extractors = {
            "pdf": PDFExtractor(),
            "scanned_pdf": ScannedPDFExtractor(),
            "image": ImageExtractor(),
            "docx": DocxExtractor(),
            "txt": TxtExtractor(),
        }

    def extract(self, file_path: str) -> str:
        """
        Analyze the file and extract text using the correct extractor.
        """

        document_type = self.analyzer.analyze(file_path)

        extractor = self.extractors.get(document_type)

        if extractor is None:
            raise ValueError(f"No extractor available for '{document_type}'")

        extracted_text = extractor.extract(file_path)
        return self.pipeline.process(extracted_text)