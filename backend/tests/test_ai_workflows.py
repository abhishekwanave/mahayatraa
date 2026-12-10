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
