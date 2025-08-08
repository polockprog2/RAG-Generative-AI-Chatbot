from fastapi import APIRouter, Request
from app.services import llm

router = APIRouter(prefix="/query", tags=["query"])

@router.post("/")
async def query_endpoint(request: Request):
    data = await request.json()
    question = data.get("question")
    answer, error = llm.answer_question(question)
    if error:
        return {"error": error}
    return {"answer": answer}
