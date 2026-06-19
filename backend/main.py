from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from services.chat_service import get_response
from services.gemini_service import get_gemini_response
from services.openai_service import get_openai_response

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    
)

class ChatRequest(BaseModel):
    message: str
    model: str


@app.get("/")
def home():
    return {"message": "FastAPI is working!"}


@app.post("/chat")
def chat(request: ChatRequest):

    if request.model == "gemini":
        response = get_gemini_response(
            request.message
        )

    elif request.model == "openai":
        response = get_openai_response(
        request.message
    )

    elif request.model == "claude":
        response = "Claude not connected yet"

    else:
        response = "Unknown model"

    return {
        "response": response
    }