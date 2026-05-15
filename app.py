from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest):

    latest_message = request.messages[-1].content.lower()

    recommendations = []

    if "java" in latest_message:
        recommendations.append({
            "name": "Java 8 (New)",
            "url": "https://www.shl.com",
            "test_type": "K"
        })

    if "personality" in latest_message:
        recommendations.append({
            "name": "OPQ32r",
            "url": "https://www.shl.com",
            "test_type": "P"
        })

    if len(recommendations) == 0:
        return {
            "reply": "Can you share the role and skills required?",
            "recommendations": [],
            "end_of_conversation": False
        }

    return {
        "reply": f"I found {len(recommendations)} matching SHL assessments.",
        "recommendations": recommendations,
        "end_of_conversation": True
    }
