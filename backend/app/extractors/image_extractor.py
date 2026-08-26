from PIL import Image
import numpy as np

from app.models.ocr_model import ocr

from app.processors.image_processor import ImagePreprocessor

from app.extractors.base_extractor import BaseExtractor


class ImageExtractor(BaseExtractor):

    def __init__(self):

        self.preprocessor = ImagePreprocessor()

    def extract(self, file_path):

        image = Image.open(file_path)

        image = np.array(image)

        image = self.preprocessor.preprocess(image)

        result = ocr.predict(image)

        text = []

        for page in result:

            for line in page["rec_texts"]:

                text.append(line)

        return "\n".join(text)