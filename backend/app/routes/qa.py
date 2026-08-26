from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.qa_service import answer_question
from app.services.ai_service import generate_ai_answer

router = APIRouter()


class QARequest(BaseModel):
    file_id: str
    question: str


@router.post("/qa")
async def qa_endpoint(req: QARequest):
    try:
        # Prefer AI-generated answer when available; falls back to extractive if no API key or on error
        result = generate_ai_answer(req.file_id, req.question)
        return {
            "success": True,
            "file_id": req.file_id,
            "question": req.question,
            "answer": result.get("answer", ""),
            "sources": result.get("sources", []),
            "scores": result.get("scores", []),
            # include a flag so consumers can tell if LLM was used
            "used_llm": bool(result.get("llm", False)),
        }
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
