import json
import re
from pathlib import PurePosixPath
from typing import Any

from ai_engine import generate_ai_reply


def _extract_json(text: str) -> dict[str, Any] | None:
    """Parse a JSON object, including one surrounded by a Markdown code fence."""
    candidate = text.strip()
    candidate = re.sub(r"^```(?:json)?\s*", "", candidate, flags=re.IGNORECASE)
    candidate = re.sub(r"\s*```$", "", candidate)
    try:
        value = json.loads(candidate)
        return value if isinstance(value, dict) else None
    except json.JSONDecodeError:
        pass

    # Recover the first complete-looking JSON object from explanatory text.
    start = candidate.find("{")
    end = candidate.rfind("}")
    if start >= 0 and end > start:
        try:
            value = json.loads(candidate[start:end + 1])
            return value if isinstance(value, dict) else None
        except json.JSONDecodeError:
            return None
    return None


def _safe_path(value: Any) -> str | None:
    if not isinstance(value, str):
        return None
    path = value.strip().replace("\\", "/")
    pure = PurePosixPath(path)
    if not path or pure.is_absolute() or ".." in pure.parts:
        return None
    # Do not permit drive-letter paths or empty/dot-only paths.
    if re.match(r"^[a-zA-Z]:", path) or path in {".", "./"}:
        return None
    return str(pure)


def generate_code(
    prompt: str,
    language: str = "python",
    project_type: str = "general",
) -> dict[str, Any]:
    if not prompt or not prompt.strip():
        raise ValueError("A project description is required.")

    system_prompt = (
        "You are Aladdin AI, an expert software project generator. "
        "Return ONLY one valid JSON object, with no Markdown fences or extra text, "
        "using this exact structure: "
        '{"project_name":"Short project name","files":['
        '{"path":"relative/path.ext","content":"complete file contents"}]}. '
        "Include all essential files for the requested project. "
        "Use relative safe paths, never absolute paths or ../. "
        "Do not omit file contents. Do not claim that code was executed or tested. "
        "Keep the project appropriate to the requested language and project type."
    )
    user_prompt = (
        f"Requested language: {language}\n"
        f"Project type: {project_type}\n"
        f"Project request:\n{prompt.strip()}"
    )
    raw = generate_ai_reply(prompt=user_prompt, system_prompt=system_prompt)
    data = _extract_json(raw)

    files: list[dict[str, str]] = []
    project_name = "Aladdin Project"
    if data:
        candidate_name = data.get("project_name")
        if isinstance(candidate_name, str) and candidate_name.strip():
            project_name = candidate_name.strip()[:120]
        candidate_files = data.get("files")
        if isinstance(candidate_files, list):
            for item in candidate_files:
                if not isinstance(item, dict):
                    continue
                path = _safe_path(item.get("path"))
                content = item.get("content")
                if path and isinstance(content, str):
                    files.append({"path": path, "content": content})

    # A safe fallback keeps the frontend contract intact if the model returns
    # plain text rather than the requested JSON.
    if not files:
        extension = {
            "python": "py",
            "javascript": "js",
            "typescript": "ts",
            "html": "html",
            "css": "css",
            "java": "java",
            "c++": "cpp",
        }.get(language.strip().lower(), "txt")
        files = [{"path": f"main.{extension}", "content": raw.strip()}]

    return {
        "project_name": project_name,
        "files": files,
    }
