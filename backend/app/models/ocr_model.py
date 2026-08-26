from paddleocr import PaddleOCR

ocr = PaddleOCR(

    use_doc_orientation_classify=True,

    use_doc_unwarping=True,

    use_textline_orientation=True,

    lang="en",

    device="cpu"

)