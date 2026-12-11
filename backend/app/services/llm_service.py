"""Google Gemini LLM service using the official google-genai SDK with error and quota handling."""

import logging
import os
from typing import Any

from google import genai
from google.genai import errors as genai_errors
from google.genai import types as genai_types

from app.config import settings

logger = logging.getLogger(__name__)


def _get_api_key() -> str:
    """Read GEMINI_API_KEY from settings or process environment without logging it."""
    return (settings.GEMINI_API_KEY or os.getenv("GEMINI_API_KEY", "")).strip()


def _get_model_name() -> str:
    return (settings.GEMINI_MODEL or os.getenv("GEMINI_MODEL", "gemini-2.5-flash-lite")).strip()


def _create_client(api_key: str, timeout_seconds: float | None = None) -> genai.Client:
    timeout_ms = max(1000, int((timeout_seconds or settings.GEMINI_TIMEOUT_SECONDS) * 1000))
    return genai.Client(
        api_key=api_key,
        http_options=genai_types.HttpOptions(timeout=timeout_ms),
    )


def _classify_api_error(exc: genai_errors.APIError) -> tuple[str, str]:
    """Return (error_code, user_safe_message) for a Google GenAI APIError."""
    status_code = getattr(exc, "code", None)
    status_text = str(getattr(exc, "status", "") or "").upper()
    msg_lower = str(getattr(exc, "message", "") or exc).lower()

    if status_code == 429 or "RESOURCE_EXHAUSTED" in status_text or "quota" in msg_lower or "rate limit" in msg_lower:
        return (
            "rate_limit",
            "Gemini free-tier quota or rate limit reached. Showing grounded knowledge-base summary instead; please try again shortly.",
        )
    if (
        status_code in {401, 403}
        or (status_code == 400 and "api key" in msg_lower)
        or "api_key_invalid" in msg_lower
        or "api key not valid" in msg_lower
        or "PERMISSION_DENIED" in status_text
        or "UNAUTHENTICATED" in status_text
    ):
        return (
            "invalid_api_key",
            "Gemini API key is invalid or unauthorized. Please verify GEMINI_API_KEY on the backend.",
        )
    if status_code == 404 or "NOT_FOUND" in status_text or "not found" in msg_lower:
        return (
            "model_unavailable",
            f"Configured Gemini model '{_get_model_name()}' is unavailable for this API key or endpoint.",
        )
    return (
        "api_error",
        f"Gemini service is temporarily unavailable (status {status_code or 'unknown'}).",
    )


def check_gemini_health() -> dict[str, Any]:
    """Check whether Gemini API key is configured and the configured model is accessible."""
    api_key = _get_api_key()
    model_name = _get_model_name()

    if not api_key:
        return {
            "available": False,
            "api_key_configured": False,
            "configured_model": model_name,
            "model_ready": False,
            "error": "GEMINI_API_KEY is not configured.",
        }

    try:
        client = _create_client(api_key, timeout_seconds=3.0)
        model_info = client.models.get(model=model_name)
        resolved_name = getattr(model_info, "name", model_name)
        return {
            "available": True,
            "api_key_configured": True,
            "configured_model": model_name,
            "model_ready": True,
            "resolved_model": resolved_name,
        }
    except genai_errors.APIError as exc:
        code, safe_msg = _classify_api_error(exc)
        logger.warning("Gemini health check failed (%s).", code)
        return {
            "available": False,
            "api_key_configured": True,
            "configured_model": model_name,
            "model_ready": False,
            "error_code": code,
            "error": safe_msg,
        }
    except Exception as exc:
        logger.warning("Gemini health check network/client error: %s", type(exc).__name__)
        return {
            "available": False,
            "api_key_configured": True,
            "configured_model": model_name,
            "model_ready": False,
            "error_code": "network_error",
            "error": "Unable to reach Gemini API due to a network or timeout error.",
        }


def generate_gemini_response(
    prompt: str,
    system_prompt: str = "",
    temperature: float = 0.2,
) -> dict[str, Any]:
    """Call Google Gemini via google-genai SDK with strict timeout and structured error handling."""
    api_key = _get_api_key()
    model_name = _get_model_name()

    if not api_key:
        return {
            "ok": False,
            "text": "",
            "model": model_name,
            "error_code": "missing_api_key",
            "error": "GEMINI_API_KEY is not configured on the backend.",
        }

    try:
        client = _create_client(api_key)
        config = genai_types.GenerateContentConfig(
            temperature=temperature,
            system_instruction=system_prompt if system_prompt else None,
        )
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
            config=config,
        )
        text = str(getattr(response, "text", "") or "").strip()
        if not text:
            return {
                "ok": False,
                "text": "",
                "model": model_name,
                "error_code": "empty_response",
                "error": "Gemini returned an empty response.",
            }
        return {
            "ok": True,
            "text": text,
            "model": model_name,
            "error_code": None,
            "error": None,
        }
    except genai_errors.APIError as exc:
        code, safe_msg = _classify_api_error(exc)
        logger.warning("Gemini API error (%s); returning fallback signal.", code)
        return {
            "ok": False,
            "text": "",
            "model": model_name,
            "error_code": code,
            "error": safe_msg,
        }
    except Exception as exc:
        logger.warning("Gemini request failed (%s); returning fallback signal.", type(exc).__name__)
        return {
            "ok": False,
            "text": "",
            "model": model_name,
            "error_code": "network_error",
            "error": "Gemini request failed due to a network or timeout error.",
        }
