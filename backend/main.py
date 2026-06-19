from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from services.chat_service import get_response
from services.gemini_service import get_gemini_response
from services.openai_service import get_openai_response
from routers.chat_router import router as chat_router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    
)

app.include_router(chat_router)

class ChatRequest(BaseModel):
    message: str
    model: str


@app.get("/")
def home():
    return {"message": "FastAPI is working!"}


@app.post("/chat")
def chat(request: ChatRequest):

    response = get_response(
        request.message,
        request.model
    )

    return {
        "response": response
    }