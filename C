from ai_engine import generate_ai_reply


def generate_code(prompt: str, language: str = "python") -> str:
    system_prompt = (
        f"You are an expert {language} programmer. "
        f"Write clean, working, well-structured {language} code based on the user's request. "
        "Provide the code clearly with brief explanations only if necessary."
    )
    user_prompt = f"Language: {language}\nTask: {prompt}"
    return generate_ai_reply(prompt=user_prompt, system_prompt=system_prompt)

