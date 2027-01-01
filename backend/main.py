"""AI Study Assistant backend - FastAPI.

Final-year BCA standout project: turn notes into flashcards and quiz questions.
The summariser is rule-based for now (no API key needed); an LLM provider
can be plugged into summarise() later without changing the API.
"""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI Study Assistant")

class Notes(BaseModel):
    text: str

def summarise(text: str, max_sentences: int = 3) -> str:
    sentences = [s.strip() for s in text.replace("\n", " ").split(".") if s.strip()]
    return ". ".join(sentences[:max_sentences]) + ("." if sentences else "")

def make_flashcards(text: str):
    cards = []
    for line in text.splitlines():
        if ":" in line:
            term, definition = line.split(":", 1)
            if term.strip() and definition.strip():
                cards.append({"question": f"What is {term.strip()}?", "answer": definition.strip()})
    return cards

def make_quiz(text: str):
    return [{"question": c["question"], "answer": c["answer"]} for c in make_flashcards(text)]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/summarise")
def summarise_notes(notes: Notes):
    return {"summary": summarise(notes.text)}

@app.post("/flashcards")
def flashcards(notes: Notes):
    return {"flashcards": make_flashcards(notes.text)}

@app.post("/quiz")
def quiz(notes: Notes):
    return {"questions": make_quiz(notes.text)}
