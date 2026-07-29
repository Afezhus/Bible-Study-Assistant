from fastapi import APIRouter, Query

from app.services.bible_service import get_verse


router = APIRouter(
    prefix="/bible",
    tags=["Bible"]
)


@router.get("/verse")
def verse(
    book: str = Query(...),
    chapter: int = Query(...),
    verse: int = Query(...)
):
    return get_verse(
        book,
        chapter,
        verse
    )