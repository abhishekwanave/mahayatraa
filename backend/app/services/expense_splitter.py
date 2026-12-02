"""Group Expense Splitter and Actual Expense Tracker service."""

from sqlalchemy.orm import Session
from app.models import Settlement, Trip, TripExpense, TripMember


CATEGORY_TO_BUDGET_KEY = {
    "expcat-transport": ("transportation_inr", "Transportation"),
    "expcat-accommodation": ("accommodation_inr", "Accommodation"),
    "expcat-food": ("food_inr", "Food & Dining"),
    "expcat-entry-fees": ("entry_fees_inr", "Entry Fees & Permits"),
    "expcat-activities": ("activities_inr", "Activities & Guides"),
    "expcat-miscellaneous": ("miscellaneous_inr", "Miscellaneous"),
}


def compute_equal_shares(amount_inr: float, member_ids: list[str]) -> list[tuple[str, float]]:
    """Split amount_inr equally across member_ids, adjusting rounding remainder on the first member."""
    n = len(member_ids)
    if n == 0:
        raise ValueError("At least one trip member is required to split an expense.")
    base = round(amount_inr / n, 2)
    shares = [(mid, base) for mid in member_ids]
    diff = round(amount_inr - sum(s[1] for s in shares), 2)
    if diff != 0:
        shares[0] = (shares[0][0], round(shares[0][1] + diff, 2))
    return shares


def compute_expense_summary(db: Session, trip: Trip) -> dict:
    """Compute category comparisons, member net balances, and simplified settlement transfers."""
    members: list[TripMember] = trip.members
    expenses: list[TripExpense] = trip.expenses
    settlements: list[Settlement] = trip.settlements

    total_actual = round(sum(e.amount_inr for e in expenses), 2)
    total_estimated = round(trip.budget.total_estimated_inr, 2) if trip.budget else 0.0

    # Category comparison
    actual_by_cat: dict[str, float] = {k: 0.0 for k in CATEGORY_TO_BUDGET_KEY}
    for e in expenses:
        cat = e.category_id if e.category_id in actual_by_cat else "expcat-miscellaneous"
        actual_by_cat[cat] = round(actual_by_cat[cat] + e.amount_inr, 2)

    category_comparison = []
    for cat_id, (budget_attr, label) in CATEGORY_TO_BUDGET_KEY.items():
        est_val = round(getattr(trip.budget, budget_attr, 0.0), 2) if trip.budget else 0.0
        act_val = actual_by_cat[cat_id]
        category_comparison.append(
            {
                "category_id": cat_id,
                "label": label,
                "estimated_inr": est_val,
                "actual_inr": act_val,
                "variance_inr": round(est_val - act_val, 2),
            }
        )

    # Member balances
    paid_map = {m.id: 0.0 for m in members}
    share_map = {m.id: 0.0 for m in members}
    settlement_net = {m.id: 0.0 for m in members}
    member_names = {m.id: m.name for m in members}

    for e in expenses:
        if e.paid_by_member_id in paid_map:
            paid_map[e.paid_by_member_id] += e.amount_inr
        for s in e.shares:
            if s.member_id in share_map:
                share_map[s.member_id] += s.share_amount_inr

    # When A pays a settlement to B: A's net balance increases (+amount), B's decreases (-amount)
    for st in settlements:
        if st.from_member_id in settlement_net:
            settlement_net[st.from_member_id] += st.amount_inr
        if st.to_member_id in settlement_net:
            settlement_net[st.to_member_id] -= st.amount_inr

    member_balances = []
    net_balances: dict[str, float] = {}
    for m in members:
        paid = round(paid_map[m.id], 2)
        share = round(share_map[m.id], 2)
        s_net = round(settlement_net[m.id], 2)
        net = round(paid - share + s_net, 2)
        net_balances[m.id] = net
        member_balances.append(
            {
                "member_id": m.id,
                "member_name": m.name,
                "total_paid_inr": paid,
                "total_share_inr": share,
                "settlement_net_inr": s_net,
                "net_balance_inr": net,
            }
        )

    # Greedy settlement simplification
    creditors = [[mid, bal] for mid, bal in net_balances.items() if bal > 0.5]
    debtors = [[mid, -bal] for mid, bal in net_balances.items() if bal < -0.5]
    creditors.sort(key=lambda x: x[1], reverse=True)
    debtors.sort(key=lambda x: x[1], reverse=True)

    suggested_settlements = []
    i, j = 0, 0
    while i < len(debtors) and j < len(creditors):
        debtor_id, debt_amt = debtors[i]
        creditor_id, cred_amt = creditors[j]
        transfer = round(min(debt_amt, cred_amt), 2)
        if transfer > 0.5:
            suggested_settlements.append(
                {
                    "from_member_id": debtor_id,
                    "from_member_name": member_names.get(debtor_id, debtor_id),
                    "to_member_id": creditor_id,
                    "to_member_name": member_names.get(creditor_id, creditor_id),
                    "amount_inr": transfer,
                }
            )
        debtors[i][1] = round(debt_amt - transfer, 2)
        creditors[j][1] = round(cred_amt - transfer, 2)
        if debtors[i][1] <= 0.5:
            i += 1
        if creditors[j][1] <= 0.5:
            j += 1

    recorded_settlements = [
        {
            "id": st.id,
            "trip_id": st.trip_id,
            "from_member_id": st.from_member_id,
            "from_member_name": member_names.get(st.from_member_id, st.from_member_id),
            "to_member_id": st.to_member_id,
            "to_member_name": member_names.get(st.to_member_id, st.to_member_id),
            "amount_inr": round(st.amount_inr, 2),
            "settled_date": st.settled_date,
            "notes": st.notes,
        }
        for st in settlements
    ]

    return {
        "trip_id": trip.id,
        "total_actual_spent_inr": total_actual,
        "total_estimated_budget_inr": total_estimated,
        "variance_inr": round(total_estimated - total_actual, 2),
        "category_comparison": category_comparison,
        "member_balances": member_balances,
        "suggested_settlements": suggested_settlements,
        "recorded_settlements": recorded_settlements,
    }
