import os
import shutil
import uuid

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.services.text_extractor import TextExtractor
from app.services.text_cleaner import clean_text
from app.services.lang_detector import detect_language
from app.services.qa_service import save_document

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

text_extractor = TextExtractor()


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """
    Upload a document, extract cleaned text, persist it for Q&A and return a document id.
    """

    try:
        # Generate unique filename for the uploaded binary (temporary)
        extension = os.path.splitext(file.filename)[1]
        filename = f"{uuid.uuid4()}{extension}"
        file_path = os.path.join(UPLOAD_DIR, filename)

        # Save uploaded file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Extract text
        extracted_text = text_extractor.extract(file_path)

        # Clean text
        cleaned_text = clean_text(extracted_text)

        # Detect language
        language = detect_language(cleaned_text)

        # Persist cleaned text for QA and return an id clients can use
        file_id = uuid.uuid4().hex
        save_document(file_id, file.filename, language, cleaned_text)

        return {
            "success": True,
            "file_id": file_id,
            "filename": file.filename,
            "language": language,
            "text": cleaned_text,
            "snippet": cleaned_text[:1000],
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:
        # Delete uploaded binary file
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
        except Exception:
            pass