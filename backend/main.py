from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.chat_router import router as chat_router
from fastapi import Depends
from routers.artifact_router import (
    router as artifact_router
)
from routers.preview_router import router as preview_router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    
)

app.include_router(chat_router)
app.include_router(artifact_router)
app.include_router(preview_router)

@app.get("/")
def home():
    return {"message": "FastAPI is working!"}
