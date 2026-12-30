from ai_engine import generate_ai_reply


def review_code(code: str, language: str = "python") -> str:
    if not code or not code.strip():
        raise ValueError("Code is required for review.")

    system_prompt = (
        f"You are an experienced {language} code reviewer. "
        "Review the supplied code for correctness, bugs, security concerns, "
        "readability, and maintainability. Give prioritized findings and "
        "practical recommendations. Do not claim that you executed the code."
    )
    user_prompt = f"Language: {language}\nReview this code:\n\n{code}"
    return generate_ai_reply(prompt=user_prompt, system_prompt=system_prompt)


def debug_code(
    code: str,
    error: str | None = None,
    language: str = "python",
) -> dict[str, str]:
    if not code or not code.strip():
        raise ValueError("Code is required for debugging.")

    system_prompt = (
        f"You are an expert {language} debugger. "
        "Identify the likely root cause, explain the issue, and provide a "
        "corrected version of the relevant code. Clearly distinguish confirmed "
        "facts from likely causes. Do not claim that you executed or tested code."
    )
    parts = [f"Language: {language}", f"Code:\n{code}"]
    if error and error.strip():
        parts.append(f"Reported error:\n{error.strip()}")
    user_prompt = "\n\n".join(parts)
    analysis = generate_ai_reply(prompt=user_prompt, system_prompt=system_prompt)

    return {
        "analysis": analysis,
    }
