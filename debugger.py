from ai_engine import generate_ai_reply


def debug_code(code: str, error: str | None = None, language: str = "python") -> str:
    system_prompt = (
        f"You are an expert {language} debugger. "
        "Identify the root cause of the bug or error, explain it clearly and concisely, "
        "and provide the corrected code."
    )
    parts = [f"Language: {language}", f"Code:\n{code}"]
    if error:
        parts.append(f"Error:\n{error}")
    user_prompt = "\n\n".join(parts)
    return generate_ai_reply(prompt=user_prompt, system_prompt=system_prompt)

