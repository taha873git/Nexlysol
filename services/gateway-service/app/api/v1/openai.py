from fastapi import APIRouter, Request
from pydantic import BaseModel
import time

router = APIRouter()

class ChatCompletionRequest(BaseModel):
    model: str = "qwen2.5-7b-instruct"
    messages: list

@router.get("/models")
def list_models():
    return {"object": "list", "data": []}

@router.post("/chat/completions")
def chat_completions(request: ChatCompletionRequest):
    return {
        "id": "chatcmpl_stub",
        "object": "chat.completion",
        "created": int(time.time()),
        "model": request.model,
        "choices": [{
            "index": 0,
            "message": {
                "role": "assistant",
                "content": "stub"
            },
            "finish_reason": "stop"
        }],
        "usage": {
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0
        }
    }
