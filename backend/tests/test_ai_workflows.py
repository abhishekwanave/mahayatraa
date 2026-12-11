"""Tests for document chunking, chunked RAG retrieval, LangChain QA, and LangGraph workflows."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import httpx
from app.main import app
from app.services.document_chunking_service import chunk_text
from app.services.rag_service import knowledge_service


def test_chunk_text_respects_overlap_and_size():
    sample = " ".join(f"word{i}" for i in range(1500))
    chunks = chunk_text(sample, target_tokens=800, overlap_tokens=120)
    assert len(chunks) >= 2
    assert all(len(c.split()) <= 700 for c in chunks)


def test_assistant_status_ask_and_plan_explain():
    knowledge_service.initialize()
    assert len(knowledge_service.docs) == 75
    assert len(knowledge_service.chunks) >= 75

    # Metadata-filtered chunk query
    filtered = knowledge_service.query_chunks("caves murals", top_k=3, destination_id="dest-ajanta-caves")
    assert len(filtered["results"]) >= 1
    assert all(r["destination_id"] == "dest-ajanta-caves" for r in filtered["results"])

    async def _run():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as client:
            status_res = await client.get("/api/assistant/status")
            assert status_res.status_code == 200
            status_data = status_res.json()
            assert status_data["langchain_enabled"] is True
            assert status_data["langgraph_enabled"] is True
            assert status_data["chunks_count"] >= 75
            assert "gemini" in status_data
            assert status_data["gemini"]["configured_model"] == "gemini-2.5-flash-lite"

            ask_res = await client.post(
                "/api/assistant/ask",
                json={"question": "Tell me about Ajanta Caves murals and UNESCO heritage", "top_k": 3},
            )
            assert ask_res.status_code == 200
            ask_data = ask_res.json()
            assert len(ask_data["answer"]) > 20
            assert len(ask_data["sources"]) >= 1
            assert "analyze_query" in ask_data["workflow_steps"]
            assert "retrieve_chunks" in ask_data["workflow_steps"]

            plan_res = await client.post(
                "/api/assistant/plan-explain",
                json={
                    "title": "LangGraph Heritage Preview",
                    "starting_location": "Pune, Maharashtra",
                    "destination_ids": ["dest-ajanta-caves", "dest-ellora-caves"],
                    "start_date": "2026-12-22",
                    "duration_days": 3,
                    "travellers_count": 2,
                    "travel_mode": "train",
                    "preference_tier": "standard",
                    "interests": ["heritage"],
                    "available_budget_inr": 15000,
                },
            )
            assert plan_res.status_code == 200
            plan_data = plan_res.json()
            assert len(plan_data["itinerary_items"]) >= 3
            assert len(plan_data["explanation"]) > 20
            assert plan_data["workflow_steps"] == ["schedule_itinerary", "calculate_budget", "explain_plan"]

    asyncio.run(_run())


def test_gemini_error_handling_and_fallbacks(monkeypatch):
    from google.genai import errors as genai_errors
    from app.config import settings
    from app.services import llm_service

    # 1. Missing API key
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    res_missing = llm_service.generate_gemini_response("Hello")
    assert res_missing["ok"] is False
    assert res_missing["error_code"] == "missing_api_key"

    # 2. Rate limit (429)
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "test-key-not-real")

    class _RateLimitClient:
        class models:
            @staticmethod
            def generate_content(**kwargs):
                raise genai_errors.APIError(429, {"error": {"message": "Quota exceeded", "status": "RESOURCE_EXHAUSTED"}})

    monkeypatch.setattr(llm_service, "_create_client", lambda _key: _RateLimitClient())
    res_429 = llm_service.generate_gemini_response("Hello")
    assert res_429["ok"] is False
    assert res_429["error_code"] == "rate_limit"

    # 3. Invalid API key (400/401)
    class _InvalidKeyClient:
        class models:
            @staticmethod
            def generate_content(**kwargs):
                raise genai_errors.APIError(400, {"error": {"message": "API key not valid", "status": "INVALID_ARGUMENT"}})

    monkeypatch.setattr(llm_service, "_create_client", lambda _key: _InvalidKeyClient())
    res_key = llm_service.generate_gemini_response("Hello")
    assert res_key["ok"] is False
    assert res_key["error_code"] == "invalid_api_key"

    # 4. Network/timeout error
    class _TimeoutClient:
        class models:
            @staticmethod
            def generate_content(**kwargs):
                raise TimeoutError("Request timed out")

    monkeypatch.setattr(llm_service, "_create_client", lambda _key: _TimeoutClient())
    res_net = llm_service.generate_gemini_response("Hello")
    assert res_net["ok"] is False
    assert res_net["error_code"] == "network_error"
