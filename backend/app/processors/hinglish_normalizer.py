import re

from app.processors.base_processor import BaseProcessor


PRONUNCIATION_MAP = {
    "FastAPI": "Fast API",
    "React": "React J S",
    "Next.js": "Next J S",
    "Node.js": "Node J S",
    "ChatGPT": "Chat G P T",
    "OpenAI": "Open A I",
    "GitHub": "Git Hub",
    "PyTorch": "Pie Torch",
    "TensorFlow": "Tensor Flow",
    "NumPy": "Num Pie",
    "scikit-learn": "Scikit Learn",
}


class HinglishNormalizer(BaseProcessor):

    def process(self, text: str) -> str:

        for key, value in PRONUNCIATION_MAP.items():
            text = re.sub(
                rf"\b{re.escape(key)}\b",
                value,
                text,
            )

        return text