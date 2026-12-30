import os
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from ai_engine import generate_ai_reply, is_ai_configured
from code_generator import generate_code
from debugger import debug_code, review_code

app = FastAPI(title="Aladdin AI Backend", version="2.0.0")

# Keep the existing frontend origin behavior for compatibility. In production,
# replace "*" with the exact frontend origin if credentials/cookies are added.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent
INDEX_FILE = BASE_DIR / "index.html"


class ChatRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=50000)
    system_prompt: Optional[str] = Field(default=None, max_length=20000)


class CodeRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=50000)
    language: str = Field(default="python", min_length=1, max_length=80)
    project_type: str = Field(default="general", max_length=80)


class ReviewRequest(BaseModel):
    code: str = Field(..., min_length=1, max_length=100000)
    language: str = Field(default="python", min_length=1, max_length=80)


class DebugRequest(BaseModel):
    code: str = Field(..., min_length=1, max_length=100000)
    error: Optional[str] = Field(default=None, max_length=30000)
    language: str = Field(default="python", min_length=1, max_length=80)


@app.get("/", include_in_schema=False)
async def serve_frontend():
    if not INDEX_FILE.is_file():
        raise HTTPException(status_code=404, detail="Frontend index.html was not found.")
    return FileResponse(INDEX_FILE)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "aladin-jinny",
        "api_key_configured": is_ai_configured(),
    }


@app.post("/api/chat")
async def chat_endpoint(req: ChatRequest):
    try:
        reply = generate_ai_reply(prompt=req.prompt, system_prompt=req.system_prompt)
        return {"success": True, "reply": reply}
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception:
        # Do not return provider response bodies, request headers, or secrets.
        raise HTTPException(status_code=502, detail="The AI provider request failed.")


@app.post("/api/code/generate")
async def generate_code_endpoint(req: CodeRequest):
    try:
        result = generate_code(
            prompt=req.prompt,
            language=req.language,
            project_type=req.project_type,
        )
        return {"success": True, "result": result}
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    except Exception:
        raise HTTPException(status_code=502, detail="Code generation failed.")


@app.post("/api/code/review")
async def review_code_endpoint(req: ReviewRequest):
    try:
        review = review_code(code=req.code, language=req.language)
        return {"success": True, "review": review}
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception:
        raise HTTPException(status_code=502, detail="Code review failed.")


@app.post("/api/code/debug")
async def debug_code_endpoint(req: DebugRequest):
    try:
        result = debug_code(
            code=req.code,
            error=req.error,
            language=req.language,
        )
        return {"success": True, "result": result}
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception:
        raise HTTPException(status_code=502, detail="Code debugging failed.")


# Backward-compatible aliases for the older frontend/API paths.
@app.post("/api/generate-code", include_in_schema=False)
async def legacy_generate_code_endpoint(req: CodeRequest):
    return await generate_code_endpoint(req)


@app.post("/api/debug", include_in_schema=False)
async def legacy_debug_endpoint(req: DebugRequest):
    return await debug_code_endpoint(req)
