import os

import httpx
from dotenv import load_dotenv

# Render environment variables take precedence; .env is only a local fallback.
load_dotenv()


def _read_setting(name: str, default: str = "") -> str:
    value = os.getenv(name)
    return value.strip() if isinstance(value, str) else default


def _get_api_key() -> str:
    # Support both names during migration. Prefer the explicitly requested
    # OPEN_API_KEY, then fall back to the older AI_API_KEY name.
    return _read_setting("OPEN_API_KEY") or _read_setting("AI_API_KEY")


def is_ai_configured() -> bool:
    return bool(_get_api_key())


def generate_ai_reply(prompt: str, system_prompt: str | None = None) -> str:
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Prompt must not be empty.")

    api_key = _get_api_key()
    if not api_key:
        raise RuntimeError(
            "AI API key is not configured. Set OPEN_API_KEY (or AI_API_KEY) "
            "in the service environment variables."
        )

    base_url = _read_setting(
        "AI_BASE_URL", "https://api.openai.com/v1"
    ).rstrip("/")
    model = _read_setting("AI_MODEL", "gpt-4o-mini")

    if not base_url.startswith(("https://", "http://")) or not model:
        raise RuntimeError("AI provider configuration is invalid.")

    messages = []
    if system_prompt and system_prompt.strip():
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": messages,
    }

    try:
        with httpx.Client(timeout=httpx.Timeout(60.0, connect=15.0)) as client:
            response = client.post(
                f"{base_url}/chat/completions",
                headers=headers,
                json=payload,
            )
            response.raise_for_status()
            data = response.json()
    except httpx.TimeoutException as exc:
        raise RuntimeError("The AI provider request timed out.") from exc
    except httpx.HTTPStatusError as exc:
        # Never include provider response text: it may contain sensitive details.
        raise RuntimeError(
            f"The AI provider returned HTTP {exc.response.status_code}."
        ) from exc
    except (httpx.HTTPError, ValueError) as exc:
        raise RuntimeError("Could not communicate with the AI provider.") from exc

    choices = data.get("choices") if isinstance(data, dict) else None
    if not isinstance(choices, list) or not choices:
        raise RuntimeError("The AI provider returned an empty response.")

    message = choices[0].get("message", {}) if isinstance(choices[0], dict) else {}
    content = message.get("content") if isinstance(message, dict) else None
    if not isinstance(content, str) or not content.strip():
        raise RuntimeError("The AI provider returned no text content.")

    return content.strip()
