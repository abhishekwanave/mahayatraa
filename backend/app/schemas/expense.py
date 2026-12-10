"""Pydantic schemas for Group Expense Splitter and Travel Checklist."""

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class MemberCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=80)
    email_or_phone: str = Field(default="")


class MemberOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    trip_id: str
    name: str
    email_or_phone: str


class CustomShareIn(BaseModel):
    member_id: str
    share_amount_inr: float = Field(..., ge=0.0)


class ExpenseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    category_id: str
    amount_inr: float = Field(..., gt=0.0, le=1000000.0)
    paid_by_member_id: str
    split_method: str = Field(default="equal")  # equal | custom
    expense_date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    notes: str = Field(default="")
    custom_shares: list[CustomShareIn] = Field(default_factory=list)


class ExpenseShareOut(BaseModel):
    member_id: str
    member_name: str
    share_amount_inr: float


class ExpenseOut(BaseModel):
    id: str
    trip_id: str
    title: str
    category_id: str
    amount_inr: float
    paid_by_member_id: str
    paid_by_name: str
    split_method: str
    expense_date: str
    notes: str
    created_at: datetime
    shares: list[ExpenseShareOut]


class MemberBalanceOut(BaseModel):
    member_id: str
    member_name: str
    total_paid_inr: float
    total_share_inr: float
    settlement_net_inr: float
    net_balance_inr: float  # positive = owed to them; negative = they owe


class SuggestedTransferOut(BaseModel):
    from_member_id: str
    from_member_name: str
    to_member_id: str
    to_member_name: str
    amount_inr: float


class SettlementCreate(BaseModel):
    from_member_id: str
    to_member_id: str
    amount_inr: float = Field(..., gt=0.0)
    settled_date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    notes: str = Field(default="")


class SettlementOut(BaseModel):
    id: str
    trip_id: str
    from_member_id: str
    from_member_name: str
    to_member_id: str
    to_member_name: str
    amount_inr: float
    settled_date: str
    notes: str


class ExpenseSummaryOut(BaseModel):
    trip_id: str
    total_actual_spent_inr: float
    total_estimated_budget_inr: float
    variance_inr: float
    category_comparison: list[dict]
    member_balances: list[MemberBalanceOut]
    suggested_settlements: list[SuggestedTransferOut]
    recorded_settlements: list[SettlementOut]


class ChecklistItemCreate(BaseModel):
    category: str = Field(..., min_length=1)
    title: str = Field(..., min_length=1, max_length=200)


class ChecklistItemUpdate(BaseModel):
    is_completed: bool | None = None
    title: str | None = None
    category: str | None = None


class ChecklistItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    trip_id: str
    category: str
    title: str
    is_completed: bool
    is_custom: bool
    template_id: str
    order_index: int
