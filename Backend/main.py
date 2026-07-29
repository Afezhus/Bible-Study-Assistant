from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.bible import router as bible_router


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


app.include_router(bible_router)


@app.get("/")
def home():

    return {
        "message": "AI Bible Study Assistant API is running",
        "status": "success"
    }