"""ChromaDB + TF-IDF Hybrid Knowledge Retrieval API routes."""

from fastapi import APIRouter, Query
from app.services.rag_service import knowledge_service

router = APIRouter(prefix="/api/knowledge", tags=["Knowledge"])


@router.get("/status")
def knowledge_status():
    if knowledge_service.mode == "uninitialized":
        knowledge_service.initialize()
    return {
        "mode": knowledge_service.mode,
        "document_count": len(knowledge_service.docs),
    }


@router.get("/search")
def search_knowledge(
    q: str = Query(..., min_length=2, description="Natural language query about Maharashtra destinations"),
    top_k: int = Query(default=5, ge=1, le=20),
):
    return knowledge_service.query(q, top_k=top_k)
