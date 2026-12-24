import os
from openai import AsyncOpenAI

SYSTEM_PROMPT = """
You are Aladdin AI, a helpful multilingual assistant.
Answer clearly and accurately. If the user asks for code, provide complete,
well-organized code and explain filenames and setup steps. Do not claim that
code has been executed or tested unless a separate test system actually did so.
Never ask the user to publish API keys, passwords, or other secrets.
"""

def _client():
    api_key = os.getenv("AI_API_KEY")
    if not api_key:
        raise RuntimeError("AI_API_KEY is not configured in the backend environment.")
    base_url = os.getenv("AI_BASE_URL") or None
    return AsyncOpenAI(api_key=api_key, base_url=base_url)

async def ask_ai(message: str, language: str = "auto") -> str:
    client = _client()
    model = os.getenv("AI_MODEL", "gpt-4o-mini")
    response = await client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT + f"\nPreferred response language: {language}."},
            {"role": "user", "content": message},
        ],
        temperature=0.4,
    )
    content = response.choices[0].message.content
    return content or "I couldn't generate a response. Please try again."
