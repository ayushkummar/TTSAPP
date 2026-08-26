from app.extractors.base_extractor import BaseExtractor


class TxtExtractor(BaseExtractor):

    def extract(self, file_path: str) -> str:

        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()