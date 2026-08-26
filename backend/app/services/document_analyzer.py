import os


class DocumentAnalyzer:
    """
    Determines the document type and
    chooses the appropriate extraction strategy.
    """

    IMAGE_EXTENSIONS = {
        ".jpg",
        ".jpeg",
        ".png",
        ".bmp",
        ".tiff",
        ".tif",
        ".webp",
    }

    def analyze(self, file_path: str) -> str:

        extension = os.path.splitext(file_path)[1].lower()

        # Plain text
        if extension == ".txt":
            return "txt"

        # Word document
        if extension == ".docx":
            return "docx"

        # Images
        if extension in self.IMAGE_EXTENSIONS:
            return "image"

        # PDF
        if extension == ".pdf":

            try:
                import fitz

                doc = fitz.open(file_path)

                extracted_text = ""

                # Only inspect the first few pages for speed
                pages_to_check = min(3, len(doc))

                for i in range(pages_to_check):
                    extracted_text += doc[i].get_text()

                doc.close()

                if len(extracted_text.strip()) > 100:
                    return "pdf"

                return "scanned_pdf"

            except Exception:
                raise ValueError("Invalid PDF file.")

        raise ValueError(f"Unsupported file type: {extension}")