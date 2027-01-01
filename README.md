# AI Study Assistant

Final-year BCA standout project: paste study notes and get a **summary, flashcards and quiz questions**.

## Features
- Summarise notes into key sentences
- Generate flashcards from `Term: definition` lines
- Generate quiz questions from the same notes
- FastAPI backend with clean REST endpoints
- Simple web frontend

## Tech stack
Python, FastAPI, Pydantic, HTML/CSS/JavaScript (React version planned)

## How to run
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
Then open `frontend/index.html` in a browser.

## API
- `GET /health`
- `POST /summarise` with `{"text": "..."}`
- `POST /flashcards` with `{"text": "..."}`
- `POST /quiz` with `{"text": "..."}`

## Roadmap
- [ ] Plug in an LLM provider for smarter summaries
- [ ] React frontend
- [ ] Save notes/flashcards per user (SQLite/PostgreSQL)
- [ ] Deploy live demo
- [ ] Screenshots and demo video

## What I'm learning
API design, request/response models, separating backend and frontend, and designing a project that can grow step by step.
