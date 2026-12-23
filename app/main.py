import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Kubernetes AI Assistant")

OLLAMA_URL = "http://ollama:11434/api/generate"
MODEL = "llama3.2:1b"


class ChatRequest(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"status": "healthy", "service": "ai-api"}


@app.post("/ask")
def ask_ai(request: ChatRequest):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": request.question,
                "stream": False
            },
            timeout=180
        )

        response.raise_for_status()
        result = response.json()

        return {
            "question": request.question,
            "answer": result.get("response", "")
        }

    except requests.RequestException as error:
        raise HTTPException(
            status_code=503,
            detail=f"AI model unavailable: {error}"
        )