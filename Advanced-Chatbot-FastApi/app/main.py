from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pathlib import Path

from app.chatbot_engine import get_response

app = FastAPI(title="ChatGPT-like Chatbot")

# Serve static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

BASE_DIR = Path(__file__).parent

# Home page (chat UI)
@app.get("/", response_class=HTMLResponse)
def home():
    return (BASE_DIR / "static/index.html").read_text(encoding="utf-8")

# Chat API
class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    reply = get_response(req.message)
    return {"reply": reply}
