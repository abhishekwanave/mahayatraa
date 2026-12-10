"""LangGraph StateGraph workflow for grounded MahaYatra RAG Q&A."""

from typing import Any, TypedDict
from langgraph.graph import END, START, StateGraph

from app.services.langchain_service import run_grounded_qa_chain
from app.services.rag_service import knowledge_service


class RAGWorkflowState(TypedDict, total=False):
    question: str
    top_k: int
    category_filter: str | None
    destination_id_filter: str | None
    retrieval_mode: str
    retrieved_chunks: list[dict[str, Any]]
    answer: str
    llm_used: bool
    model: str | None
    fallback_reason: str | None
    workflow_steps: list[str]


def _analyze_query_node(state: RAGWorkflowState) -> RAGWorkflowState:
    question = state["question"].strip()
    steps = list(state.get("workflow_steps", []))
    steps.append("analyze_query")
    return {
        "question": question,
        "workflow_steps": steps,
    }


def _retrieve_chunks_node(state: RAGWorkflowState) -> RAGWorkflowState:
    res = knowledge_service.query_chunks(
        query_text=state["question"],
        top_k=state.get("top_k", 4),
        category=state.get("category_filter"),
        destination_id=state.get("destination_id_filter"),
    )
    steps = list(state.get("workflow_steps", []))
    steps.append("retrieve_chunks")
    return {
        "retrieval_mode": res.get("mode", "unknown"),
        "retrieved_chunks": res.get("results", []),
        "workflow_steps": steps,
    }


def _route_after_retrieval(state: RAGWorkflowState) -> str:
    if state.get("retrieved_chunks"):
        return "generate_grounded_answer"
    return "no_context_fallback"


def _generate_grounded_answer_node(state: RAGWorkflowState) -> RAGWorkflowState:
    qa_result = run_grounded_qa_chain(
        question=state["question"],
        chunks=state.get("retrieved_chunks", []),
    )
    steps = list(state.get("workflow_steps", []))
    steps.append("generate_grounded_answer")
    return {
        "answer": qa_result["answer"],
        "llm_used": qa_result["llm_used"],
        "model": qa_result["model"],
        "fallback_reason": qa_result["fallback_reason"],
        "workflow_steps": steps,
    }


def _no_context_fallback_node(state: RAGWorkflowState) -> RAGWorkflowState:
    steps = list(state.get("workflow_steps", []))
    steps.append("no_context_fallback")
    return {
        "answer": (
            f"I could not find verified MahaYatra records matching '{state['question']}'. "
            "Try querying a Maharashtra destination, fort, cave, hill station, beach, or temple."
        ),
        "llm_used": False,
        "model": None,
        "fallback_reason": "no_matching_chunks",
        "workflow_steps": steps,
    }


def build_rag_workflow():
    graph = StateGraph(RAGWorkflowState)
    graph.add_node("analyze_query", _analyze_query_node)
    graph.add_node("retrieve_chunks", _retrieve_chunks_node)
    graph.add_node("generate_grounded_answer", _generate_grounded_answer_node)
    graph.add_node("no_context_fallback", _no_context_fallback_node)

    graph.add_edge(START, "analyze_query")
    graph.add_edge("analyze_query", "retrieve_chunks")
    graph.add_conditional_edges(
        "retrieve_chunks",
        _route_after_retrieval,
        {
            "generate_grounded_answer": "generate_grounded_answer",
            "no_context_fallback": "no_context_fallback",
        },
    )
    graph.add_edge("generate_grounded_answer", END)
    graph.add_edge("no_context_fallback", END)
    return graph.compile()


rag_workflow = build_rag_workflow()
