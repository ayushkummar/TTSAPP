from abc import ABC, abstractmethod


class BaseExtractor(ABC):
    """
    Base class for all extractors.
    Every extractor must implement extract().
    """

    @abstractmethod
    def extract(self, file_path: str) -> str:
        """
        Extract text from the given file.

        Args:
            file_path (str): Path to the uploaded file.

        Returns:
            str: Extracted text.
        """
        pass