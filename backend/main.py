from fastapi import FastAPI
from pydantic import BaseModel

# Create GenAI application
app = FastAPI(
    title="GenAI Backend",
    description="GenAI Backend to Product Launch",
    version="1.0"
)

# Request schema
class ChatRequest(BaseModel):
    message: str
    user_id: str = "guest"

# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to GenAI Backend",
        "status": "success"
    }

# Chat API
@app.post("/chat")
def chat(request: ChatRequest):
    return {
        "user_id": request.user_id,
        "question": request.message,
        "answer": "Your GenAI backend is working!"
    }

# Health API
@app.get("/health")
def health():
    return {
        "status": "running"
    }