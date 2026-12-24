import json
from ai_engine import _client

async def generate_project_code(prompt: str, language: str, project_type: str) -> dict:
    client = _client()
    model = __import__("os").getenv("AI_MODEL", "gpt-4o-mini")
    instructions = f"""
You are Aladdin AI's software coding assistant.
Create a useful starter project based on the user's request.
Target language/stack: {language}
Project type: {project_type}

Return ONLY valid JSON with this structure:
{{
  "project_name": "short-name",
  "summary": "short explanation",
  "files": [
    {{"path": "relative/path.ext", "content": "complete file content"}}
  ],
  "setup_steps": ["step 1", "step 2"]
}}

Rules:
- Use relative file paths only. Do not use absolute paths or ../ traversal.
- Do not include secrets, real API keys, passwords, or private credentials.
- Do not include code that steals data, bypasses authentication, or harms systems.
- Do not claim files were executed or tested.
- Keep the project reasonably scoped. Include all essential files.
"""
    response = await client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": instructions},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
        response_format={"type": "json_object"},
    )
    raw = response.choices[0].message.content or "{}"
    try:
        result = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise RuntimeError("AI returned an invalid project format. Please retry.") from exc

    # Validate generated paths before returning them to the browser.
    files = result.get("files", [])
    if not isinstance(files, list):
        raise RuntimeError("AI returned an invalid files list.")
    for item in files:
        path = item.get("path", "")
        if not isinstance(path, str) or not path or path.startswith(("/", "\\")) or ".." in path.split("/"):
            raise RuntimeError("AI returned an unsafe file path; generation was rejected.")
        if not isinstance(item.get("content"), str):
            raise RuntimeError("AI returned a file without text content.")
    return result
