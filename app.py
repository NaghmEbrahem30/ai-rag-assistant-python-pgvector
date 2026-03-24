"""Minimal starter for AI RAG assistant (Python + pgvector)."""
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}
