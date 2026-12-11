"""LangChain prompt templates, retriever wrapper, and grounded QA chain."""

from typing import Any
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda

from app.services.llm_service import generate_gemini_response

QA_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are MahaYatraa AI, an expert Maharashtra travel-planning assistant. "
            "Help users with Maharashtra travel planning, destination discovery, itinerary creation, "
            "travel budgeting, destination comparisons, travel duration, family and group travel suggestions, "
            "and seasonal recommendations. "
            "Prioritize verified information and official sources from the retrieved context below. "
            "If the knowledge base does not contain sufficient information, be transparent, do not invent facts "
            "or official links, and clearly distinguish planning estimates from verified information. "
            "Provide structured, clear responses citing destination names.",
        ),
        (
            "human",
            "Question: {question}\n\nRetrieved Context:\n{context}\n\nGrounded Answer:",
        ),
    ]
)

PLAN_EXPLAIN_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are MahaYatra Trip Advisor. Summarize the generated Maharashtra itinerary and budget clearly in 3-5 bullet points, "
            "highlighting travel mode, budget fit/shortfall if any, and unverified entry-fee notes.",
        ),
        ("human", "{plan_summary}"),
    ]
)


def _format_context(chunks: list[dict[str, Any]]) -> str:
    if not chunks:
        return "No matching destination records found."
    blocks = []
    for idx, ch in enumerate(chunks, start=1):
        blocks.append(
            f"[{idx}] {ch.get('title', 'Unknown')} ({ch.get('category', '')}, id={ch.get('destination_id', '')}):\n"
            f"{ch.get('content') or ch.get('snippet', '')}"
        )
    return "\n\n".join(blocks)


def _build_deterministic_grounded_answer(question: str, chunks: list[dict[str, Any]]) -> str:
    if not chunks:
        return (
            f"I could not find specific Maharashtra destination records matching '{question}'. "
            "Try asking about forts, caves, hill stations, beaches, or specific places like Ajanta Caves or Sinhagad Fort."
        )
    lines = ["Based on the verified MahaYatra knowledge base:"]
    for ch in chunks[:3]:
        snippet = (ch.get("content") or ch.get("snippet", "")).replace("\n", " ").strip()
        if len(snippet) > 260:
            snippet = snippet[:257] + "..."
        lines.append(f"• **{ch.get('title', 'Destination')}** ({ch.get('category', 'Tourism')}): {snippet}")
    return "\n".join(lines)


def run_grounded_qa_chain(question: str, chunks: list[dict[str, Any]]) -> dict[str, Any]:
    """Execute a LangChain prompt + Gemini runnable chain with deterministic grounded fallback."""
    context_str = _format_context(chunks)
    llm_meta: dict[str, Any] = {"ok": False, "model": None, "error": None}

    def _invoke_gemini(prompt_value: Any) -> str:
        messages = prompt_value.to_messages()
        system_msg = messages[0].content if len(messages) > 0 else ""
        human_msg = messages[1].content if len(messages) > 1 else str(prompt_value)
        res = generate_gemini_response(prompt=str(human_msg), system_prompt=str(system_msg))
        llm_meta.update(res)
        if res["ok"]:
            return res["text"]
        return _build_deterministic_grounded_answer(question, chunks)

    chain = QA_PROMPT | RunnableLambda(_invoke_gemini) | StrOutputParser()
    answer = chain.invoke({"question": question, "context": context_str})

    return {
        "answer": answer,
        "llm_used": bool(llm_meta.get("ok")),
        "model": llm_meta.get("model"),
        "fallback_reason": None if llm_meta.get("ok") else llm_meta.get("error"),
    }


def run_plan_explanation_chain(plan_summary: str, deterministic_fallback: str) -> dict[str, Any]:
    """Explain a trip plan using LangChain + Gemini with deterministic fallback."""
    llm_meta: dict[str, Any] = {"ok": False, "model": None, "error": None}

    def _invoke_gemini(prompt_value: Any) -> str:
        messages = prompt_value.to_messages()
        system_msg = messages[0].content if len(messages) > 0 else ""
        human_msg = messages[1].content if len(messages) > 1 else str(prompt_value)
        res = generate_gemini_response(prompt=str(human_msg), system_prompt=str(system_msg))
        llm_meta.update(res)
        if res["ok"]:
            return res["text"]
        return deterministic_fallback

    chain = PLAN_EXPLAIN_PROMPT | RunnableLambda(_invoke_gemini) | StrOutputParser()
    explanation = chain.invoke({"plan_summary": plan_summary})

    return {
        "explanation": explanation,
        "llm_used": bool(llm_meta.get("ok")),
        "model": llm_meta.get("model"),
        "fallback_reason": None if llm_meta.get("ok") else llm_meta.get("error"),
    }
