"""LangGraph StateGraph workflow for intelligent MahaYatra trip planning & budget explanation."""

from datetime import datetime, timedelta
from typing import Any, TypedDict
from langgraph.graph import END, START, StateGraph

from app.services.budget_calculator import calculate_trip_budget
from app.services.langchain_service import run_plan_explanation_chain
from app.services.trip_planner import estimate_trip_distance_km, generate_daywise_itinerary


class TripPlanningState(TypedDict, total=False):
    title: str
    starting_location: str
    destinations: list[Any]
    start_date: str
    duration_days: int
    travellers_count: int
    travel_mode: str
    preference_tier: str
    interests: list[str]
    available_budget_inr: float
    distance_estimate_km: float | None
    end_date: str
    resolved_distance_km: float
    distance_source: str
    itinerary_items: list[dict[str, Any]]
    budget: dict[str, Any]
    explanation: str
    llm_used: bool
    model: str | None
    workflow_steps: list[str]


def _schedule_itinerary_node(state: TripPlanningState) -> TripPlanningState:
    dests = state["destinations"]
    dist_km, dist_src = estimate_trip_distance_km(
        state["starting_location"],
        dests,
        state.get("distance_estimate_km"),
    )
    itinerary = generate_daywise_itinerary(
        starting_location=state["starting_location"],
        start_date_str=state["start_date"],
        duration_days=state["duration_days"],
        destinations=dests,
        interests=state.get("interests", []),
        preference_tier=state.get("preference_tier", "standard"),
    )
    dt = datetime.strptime(state["start_date"], "%Y-%m-%d")
    end_dt = dt + timedelta(days=max(0, state["duration_days"] - 1))

    steps = list(state.get("workflow_steps", []))
    steps.append("schedule_itinerary")
    return {
        "end_date": end_dt.strftime("%Y-%m-%d"),
        "resolved_distance_km": dist_km,
        "distance_source": dist_src,
        "itinerary_items": itinerary,
        "workflow_steps": steps,
    }


def _calculate_budget_node(state: TripPlanningState) -> TripPlanningState:
    budget = calculate_trip_budget(
        destinations=state["destinations"],
        duration_days=state["duration_days"],
        travellers_count=state["travellers_count"],
        travel_mode=state["travel_mode"],
        preference_tier=state["preference_tier"],
        distance_km=state["resolved_distance_km"],
        distance_source=state["distance_source"],
        itinerary_items=state["itinerary_items"],
        available_budget_inr=state.get("available_budget_inr", 0.0),
    )
    steps = list(state.get("workflow_steps", []))
    steps.append("calculate_budget")
    return {
        "budget": budget,
        "workflow_steps": steps,
    }


def _explain_plan_node(state: TripPlanningState) -> TripPlanningState:
    budget = state["budget"]
    dest_names = ", ".join(d.name for d in state["destinations"])
    total_est = budget.get("total_estimated_inr", 0.0)
    avail = state.get("available_budget_inr", 0.0)
    meta = budget.get("breakdown_metadata", {})
    shortfall = meta.get("budget_fit", {}).get("shortfall_inr", 0.0)

    deterministic_summary = (
        f"• Route & Duration: {state['duration_days']} day(s) from {state['starting_location']} "
        f"to {dest_names} (~{state['resolved_distance_km']} km via {state['travel_mode']}).\n"
        f"• Scheduled Activities: {len(state['itinerary_items'])} non-duplicate itinerary items.\n"
        f"• Estimated Cost: INR {total_est:,.0f} total (INR {budget.get('per_person_inr', 0):,.0f} per person)."
    )
    if avail > 0 and shortfall > 0:
        deterministic_summary += (
            f"\n• Budget Alert: Exceeds available budget (INR {avail:,.0f}) by INR {shortfall:,.0f}. "
            "Consider economical tier or train/bus transport."
        )
    elif avail > 0:
        deterministic_summary += f"\n• Budget Fit: Comfortably within your INR {avail:,.0f} budget."

    res = run_plan_explanation_chain(
        plan_summary=deterministic_summary,
        deterministic_fallback=deterministic_summary,
    )
    steps = list(state.get("workflow_steps", []))
    steps.append("explain_plan")
    return {
        "explanation": res["explanation"],
        "llm_used": res["llm_used"],
        "model": res["model"],
        "workflow_steps": steps,
    }


def build_trip_planning_workflow():
    graph = StateGraph(TripPlanningState)
    graph.add_node("schedule_itinerary", _schedule_itinerary_node)
    graph.add_node("calculate_budget", _calculate_budget_node)
    graph.add_node("explain_plan", _explain_plan_node)

    graph.add_edge(START, "schedule_itinerary")
    graph.add_edge("schedule_itinerary", "calculate_budget")
    graph.add_edge("calculate_budget", "explain_plan")
    graph.add_edge("explain_plan", END)
    return graph.compile()


trip_planning_workflow = build_trip_planning_workflow()
