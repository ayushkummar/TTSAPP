from app.processors.layout_processor import LayoutProcessor
from app.processors.sentence_restorer import SentenceRestorer
from app.processors.paragraph_restorer import ParagraphRestorer
from app.processors.abbreviation_expander import AbbreviationExpander
from app.processors.hinglish_normalizer import HinglishNormalizer


class ProcessingPipeline:

    def __init__(self):

        self.pipeline = [
            LayoutProcessor(),
            SentenceRestorer(),
            ParagraphRestorer(),
            AbbreviationExpander(),
            HinglishNormalizer(),
        ]

    def process(self, text):

        for processor in self.pipeline:
            text = processor.process(text)

        return text