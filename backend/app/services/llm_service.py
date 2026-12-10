"""Local Ollama LLM service with health check, timeout handling, and graceful fallback."""

import logging
from typing import Any
import httpx

from app.config import settings

logger = logging.getLogger(__name__)


def check_ollama_health() -> dict[str, Any]:
    """Check whether local Ollama server is reachable and whether the configured model exists."""
    base_url = settings.OLLAMA_BASE_URL.rstrip("/")
    try:
        with httpx.Client(timeout=2.5) as client:
            resp = client.get(f"{base_url}/api/tags")
            resp.raise_for_status()
            data = resp.json()
            models = [m.get("name", "") for m in data.get("models", [])]
            model_ready = any(
                m == settings.OLLAMA_MODEL or m.startswith(f"{settings.OLLAMA_MODEL}:")
                for m in models
            )
            return {
                "available": True,
                "base_url": base_url,
                "configured_model": settings.OLLAMA_MODEL,
                "model_ready": model_ready,
                "installed_models": models,
            }
    except Exception as exc:
        return {
            "available": False,
            "base_url": base_url,
            "configured_model": settings.OLLAMA_MODEL,
            "model_ready": False,
            "installed_models": [],
            "error": str(exc),
        }


def generate_ollama_response(
    prompt: str,
    system_prompt: str = "",
    temperature: float = 0.2,
) -> dict[str, Any]:
    """Call local Ollama /api/generate with strict timeout and structured fallback status."""
    base_url = settings.OLLAMA_BASE_URL.rstrip("/")
    payload: dict[str, Any] = {
        "model": settings.OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": temperature},
    }
    if system_prompt:
        payload["system"] = system_prompt

    try:
        with httpx.Client(timeout=settings.OLLAMA_TIMEOUT_SECONDS) as client:
            resp = client.post(f"{base_url}/api/generate", json=payload)
            resp.raise_for_status()
            data = resp.json()
            text = str(data.get("response", "")).strip()
            if not text:
                return {
                    "ok": False,
                    "text": "",
                    "model": settings.OLLAMA_MODEL,
                    "error": "Empty response from Ollama.",
                }
            return {
                "ok": True,
                "text": text,
                "model": data.get("model", settings.OLLAMA_MODEL),
                "error": None,
            }
    except Exception as exc:
        logger.info("Ollama unavailable (%s); returning fallback signal.", exc)
        return {
            "ok": False,
            "text": "",
            "model": settings.OLLAMA_MODEL,
            "error": str(exc),
        }
