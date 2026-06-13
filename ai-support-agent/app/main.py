from fastapi import FastAPI
from pydantic import BaseModel

from app.agent import run_agent

app = FastAPI()


class ChatRequest(BaseModel):
    message: str


@app.post("/chat")
def chat(request: ChatRequest):
    response = run_agent(request.message)

    return {
        "response": response
    }
