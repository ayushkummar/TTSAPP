import re

from app.processors.base_processor import BaseProcessor


ABBREVIATIONS = {
    "Dr.": "Doctor",
    "Prof.": "Professor",
    "Dept.": "Department",
    "Mr.": "Mister",
    "Mrs.": "Misses",
    "Ms.": "Miss",
    "St.": "Street",
    "etc.": "etcetera",
}


class AbbreviationExpander(BaseProcessor):

    def process(self, text: str) -> str:

        for key, value in ABBREVIATIONS.items():
            text = text.replace(key, value)

        acronyms = [
            "AI",
            "ML",
            "CPU",
            "GPU",
            "API",
            "SQL",
            "USA",
            "NASA",
            "PDF",
        ]

        for word in acronyms:
            text = re.sub(
                rf"\b{word}\b",
                " ".join(word),
                text,
            )

        return text