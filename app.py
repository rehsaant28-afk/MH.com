import os
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from ai_engine import ask_ai
from code_generator import generate_project_code
from debugger import review_code

app = FastAPI(
    title="Aladdin AI Backend",
    version="1.0.0",
    description="Backend API for the Aladdin AI frontend."
)

origins = [
    item.strip()
    for item in os.getenv("ALLOWED_ORIGINS", "*").split(",")
    if item.strip()
]

# For production, set ALLOWED_ORIGINS to your exact GitHub Pages/custom domain.
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"],
)

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)
    language: Optional[str] = "auto"

class CodeRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=12000)
    language: str = Field(default="html", max_length=40)
    project_type: str = Field(default="general", max_length=80)

class ReviewRequest(BaseModel):
    code: str = Field(min_length=1, max_length=30000)
    language: str = Field(default="python", max_length=40)
    error_message: Optional[str] = Field(default=None, max_length=6000)

@app.get("/")
def root():
    return {"name": "Aladdin AI Backend", "status": "running", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/chat")
async def chat(request: ChatRequest):
    try:
        answer = await ask_ai(request.message, request.language or "auto")
        return {"success": True, "reply": answer}
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception:
        raise HTTPException(status_code=502, detail="AI provider request failed. Check backend logs.")

@app.post("/api/code/generate")
async def generate_code(request: CodeRequest):
    try:
        result = await generate_project_code(
            prompt=request.prompt,
            language=request.language,
            project_type=request.project_type,
        )
        return {"success": True, "result": result}
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception:
        raise HTTPException(status_code=502, detail="Code generation failed. Check backend logs.")

@app.post("/api/code/review")
async def code_review(request: ReviewRequest):
    try:
        result = await review_code(
            code=request.code,
            language=request.language,
            error_message=request.error_message,
        )
        return {"success": True, "review": result}
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception:
        raise HTTPException(status_code=502, detail="Code review failed. Check backend logs.")
