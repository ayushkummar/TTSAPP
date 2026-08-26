from pdf2image import convert_from_path

import numpy as np

from concurrent.futures import ThreadPoolExecutor

from app.models.ocr_model import ocr

from app.extractors.base_extractor import BaseExtractor

from app.processors.image_processor import ImagePreprocessor


class ScannedPDFExtractor(BaseExtractor):

    def __init__(self):

        self.preprocessor = ImagePreprocessor()

    def process_page(self, image):

        image = np.array(image)

        image = self.preprocessor.preprocess(image)

        result = ocr.predict(image)

        page_text = []

        for page in result:

            for line in page["rec_texts"]:

                page_text.append(line)

        return "\n".join(page_text)

    def extract(self, file_path):

        pages = convert_from_path(file_path)

        with ThreadPoolExecutor(max_workers=4) as executor:

            results = executor.map(

                self.process_page,

                pages

            )

        return "\n\n".join(results)