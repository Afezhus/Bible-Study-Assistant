from fastapi import APIRouter

from app.models.schemas import Question
from app.services.llm_service import ask_llm

router = APIRouter(
    prefix="/api",
    tags=["Ask"]
)


@router.post("/ask")
def ask_question(question: Question):

    print("========== ASK ENDPOINT HIT ==========")
    print(question)

    answer = ask_llm(question.prompt)

    print("========== RESPONSE READY ==========")

    return {
        "answer": answer
    }