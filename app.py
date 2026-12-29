import os
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

from ai_engine import generate_ai_reply
from code_generator import generate_code
from debugger import debug_code

app = FastAPI(title="Aladdin AI Backend", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://rehsaant28-afk.github.io",
        "http://localhost:3000",
        "http://127.0.0.1:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent
INDEX_FILE = BASE_DIR / "index.html"

@app.get("/", include_in_schema=False)
async def serve_frontend():
    return FileResponse(INDEX_FILE)

class ChatRequest(BaseModel):
    prompt: str
    system_prompt: str | None = None

class CodeRequest(BaseModel):
    prompt: str
    language: str = "python"

class DebugRequest(BaseModel):
    code: str
    error: str | None = None
    language: str = "python"

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "aladdin-ai",
        "api_key_configured": bool(os.getenv("AI_API_KEY")),
    }

@app.post("/api/chat")
async def chat_endpoint(req: ChatRequest):
    try:
        reply = generate_ai_reply(prompt=req.prompt, system_prompt=req.system_prompt)
        return {"reply": reply}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@app.post("/api/generate-code")
async def generate_code_endpoint(req: CodeRequest):
    try:
        result = generate_code(prompt=req.prompt, language=req.language)
        return {"code": result}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@app.post("/api/debug")
async def debug_endpoint(req: DebugRequest):
    try:
        result = debug_code(code=req.code, error=req.error, language=req.language)
        return {"analysis": result}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
