from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.models.schemas import Question
from app.services.llm_service import ask_llm


app = FastAPI(
    title="AI Bible Study Assistant",
    version="1.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():

    return {
        "message": "AI Bible Study Assistant API is running",
        "status": "success"
    }


@app.post("/ask")
def ask_question(question: Question):

    print("========== ASK ENDPOINT HIT ==========")
    print(question)

    answer = ask_llm(question.prompt)

    print("========== RESPONSE READY ==========")

    return {
        "answer": answer
    }