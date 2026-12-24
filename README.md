# Aladdin AI Backend (starter)

A FastAPI backend starter for the Aladdin AI frontend.

## API routes

- `GET /` — service information
- `GET /health` — health check
- `POST /api/chat` — AI chat
- `POST /api/code/generate` — generate a project as JSON files
- `POST /api/code/review` — review code and suggest fixes
- `/docs` — interactive API documentation

## GitHub repository layout

Put this folder inside your repository as:

```text
Aladdin-AI/
├── frontend/
│   └── index.html
└── backend/
    ├── app.py
    ├── ai_engine.py
    ├── code_generator.py
    ├── debugger.py
    ├── requirements.txt
    ├── .env.example
    └── README.md
```

## Deploy on Render

Create a **Web Service** connected to your GitHub repository.

- Root Directory: `backend`
- Build Command: `pip install -r requirements.txt`
- Start Command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
- Health Check Path: `/health`

Add these Environment Variables in Render:

- `AI_API_KEY` — your AI provider API key (keep it private)
- `AI_MODEL` — a model supported by your provider, for example `gpt-4o-mini`
- `ALLOWED_ORIGINS` — your exact deployed frontend origin, e.g. `https://yourname.github.io`

If your provider uses an OpenAI-compatible API, set `AI_BASE_URL` to its documented base URL.
Do not put API keys in HTML, JavaScript, GitHub, or public messages.

## Local run (optional)

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
# Set AI_API_KEY in your local shell environment.
uvicorn app:app --reload
```

Open `http://127.0.0.1:8000/docs`.

## Important limitations

This starter generates code and reviews code, but it does **not** execute AI-generated
code. A separate isolated sandbox with strict resource limits is required before adding
automatic run/test/debug features. Do not run untrusted generated code directly on the
Render web service.

The frontend must be updated to call the API routes above. The existing HTML endpoint
may need its request/response handling adjusted to match this backend.
