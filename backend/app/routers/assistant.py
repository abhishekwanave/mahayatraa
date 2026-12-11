"""AI Travel Assistant API routes powered by Chunked RAG, LangChain, LangGraph, and Google Gemini."""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Destination
from app.schemas.trip import TripGenerateRequest
from app.services.llm_service import check_gemini_health
from app.services.rag_service import knowledge_service
from app.workflows.rag_workflow import rag_workflow
from app.workflows.trip_planning_workflow import trip_planning_workflow

router = APIRouter(prefix="/api/assistant", tags=["AI Assistant"])


class AskAssistantRequest(BaseModel):
    question: str = Field(..., min_length=2, max_length=500)
    top_k: int = Field(default=4, ge=1, le=10)
    category: str | None = None
    destination_id: str | None = None


@router.get("/status")
def assistant_status():
    if knowledge_service.mode == "uninitialized":
        knowledge_service.initialize()
    gemini = check_gemini_health()
    return {
        "rag_mode": knowledge_service.mode,
        "documents_count": len(knowledge_service.docs),
        "chunks_count": len(knowledge_service.chunks),
        "langchain_enabled": True,
        "langgraph_enabled": True,
        "gemini": gemini,
    }


@router.post("/ask")
def ask_assistant(payload: AskAssistantRequest):
    result = rag_workflow.invoke(
        {
            "question": payload.question,
            "top_k": payload.top_k,
            "category_filter": payload.category,
            "destination_id_filter": payload.destination_id,
            "workflow_steps": [],
        }
    )
    return {
        "question": result.get("question", payload.question),
        "answer": result.get("answer", ""),
        "sources": result.get("retrieved_chunks", []),
        "mode": result.get("retrieval_mode", knowledge_service.mode),
        "llm_used": bool(result.get("llm_used", False)),
        "model": result.get("model"),
        "fallback_reason": result.get("fallback_reason"),
        "workflow_steps": result.get("workflow_steps", []),
    }


@router.post("/plan-explain")
def smart_plan_with_explanation(payload: TripGenerateRequest, db: Session = Depends(get_db)):
    dest_map = {d.id: d for d in db.query(Destination).filter(Destination.id.in_(payload.destination_ids)).all()}
    ordered = []
    for did in payload.destination_ids:
        if did not in dest_map:
            raise HTTPException(status_code=404, detail=f"Destination '{did}' not found.")
        if dest_map[did] not in ordered:
            ordered.append(dest_map[did])

    result = trip_planning_workflow.invoke(
        {
            "title": payload.title,
            "starting_location": payload.starting_location,
            "destinations": ordered,
            "start_date": payload.start_date,
            "duration_days": payload.duration_days,
            "travellers_count": payload.travellers_count,
            "travel_mode": payload.travel_mode,
            "preference_tier": payload.preference_tier,
            "interests": payload.interests,
            "available_budget_inr": payload.available_budget_inr,
            "distance_estimate_km": payload.distance_estimate_km,
            "workflow_steps": [],
        }
    )
    return {
        "end_date": result["end_date"],
        "distance_estimate_km": result["resolved_distance_km"],
        "distance_source": result["distance_source"],
        "itinerary_items": result["itinerary_items"],
        "budget": result["budget"],
        "explanation": result["explanation"],
        "llm_used": bool(result.get("llm_used", False)),
        "model": result.get("model"),
        "workflow_steps": result.get("workflow_steps", []),
    }
