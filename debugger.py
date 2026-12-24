from ai_engine import _client
import os

async def review_code(code: str, language: str, error_message: str | None = None) -> str:
    client = _client()
    model = os.getenv("AI_MODEL", "gpt-4o-mini")
    prompt = f"""
Review the following {language} code.
Identify likely bugs, explain why they occur, and suggest corrected code.
Do not claim you ran the code. Distinguish confirmed syntax issues from possible runtime issues.

Error message, if supplied:
{error_message or "None supplied"}

Code:
```{language}
{code}
```
"""
    response = await client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a careful senior software reviewer. Be precise and security-conscious."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content or "No review was generated."
