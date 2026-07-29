import json
import os


BASE_DIR = os.path.dirname(os.path.dirname(__file__))
BIBLE_DIR = os.path.join(BASE_DIR, "data", "bible")


def get_verse(book: str, chapter: int, verse: int):

    filename = f"{book.lower()}.json"
    filepath = os.path.join(BIBLE_DIR, filename)

    if not os.path.exists(filepath):
        return {
            "error": "Book not found."
        }

    with open(filepath, "r", encoding="utf-8") as file:
        data = json.load(file)

    # Loop through all chapters
    for ch in data["chapters"]:

        if int(ch["chapter"]) == chapter:

            # Loop through verses in that chapter
            for v in ch["verses"]:

                if int(v["verse"]) == verse:

                    return {
                        "book": book.title(),
                        "chapter": chapter,
                        "verse": verse,
                        "translation": "KJV",
                        "text": v["text"]
                    }

    return {
        "error": "Verse not found."
    }