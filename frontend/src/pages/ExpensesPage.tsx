import React, { useEffect, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { Users, Plus, Trash2, ArrowRightLeft, CheckCircle2 } from 'lucide-react';
import { api } from '../api/client';
import type { ExpenseSummary, Trip, TripExpense, TripMember } from '../types';
import { EmptyState, ErrorAlert, LoadingState } from '../components/StatusWidgets';

const EXPENSE_CATEGORIES = [
  { id: 'expcat-transport', label: 'Transportation' },
  { id: 'expcat-accommodation', label: 'Accommodation' },
  { id: 'expcat-food', label: 'Food & Dining' },
  { id: 'expcat-entry-fees', label: 'Entry Fees & Permits' },
  { id: 'expcat-activities', label: 'Activities & Guides' },
  { id: 'expcat-miscellaneous', label: 'Miscellaneous' },
];

export const ExpensesPage: React.FC = () => {
  const [searchParams] = useSearchParams();
  const [trips, setTrips] = useState<Trip[]>([]);
  const [selectedTripId, setSelectedTripId] = useState('');
  const [members, setMembers] = useState<TripMember[]>([]);
  const [expenses, setExpenses] = useState<TripExpense[]>([]);
  const [summary, setSummary] = useState<ExpenseSummary | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  // Member form
  const [newMemberName, setNewMemberName] = useState('');

  // Expense form
  const [expTitle, setExpTitle] = useState('');
  const [expCategory, setExpCategory] = useState('expcat-food');
  const [expAmount, setExpAmount] = useState('');
  const [paidBy, setPaidBy] = useState('');
  const [splitMethod, setSplitMethod] = useState<'equal' | 'custom'>('equal');
  const [expDate, setExpDate] = useState(new Date().toISOString().slice(0, 10));
  const [customShares, setCustomShares] = useState<Record<string, string>>({});

  useEffect(() => {
    api
      .getTrips()
      .then((list) => {
        setTrips(list);
        const p = searchParams.get('trip');
        if (p && list.some((t) => t.id === p)) setSelectedTripId(p);
        else if (list.length > 0) setSelectedTripId(list[0].id);
      })
      .finally(() => setLoading(false));
  }, [searchParams]);

  const loadTripExpenses = async (tripId: string) => {
    if (!tripId) return;
    setError('');
    try {
      const [mList, eList, sum] = await Promise.all([
        api.getMembers(tripId),
        api.getExpenses(tripId),
        api.getExpenseSummary(tripId),
      ]);
      setMembers(mList);
      setExpenses(eList);
      setSummary(sum);
      if (mList.length > 0 && !mList.some((m) => m.id === paidBy)) {
        setPaidBy(mList[0].id);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load expenses');
    }
  };

  useEffect(() => {
    if (selectedTripId) loadTripExpenses(selectedTripId);
  }, [selectedTripId]);

  const handleAddMember = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newMemberName.trim() || !selectedTripId) return;
    await api.addMember(selectedTripId, { name: newMemberName.trim() });
    setNewMemberName('');
    await loadTripExpenses(selectedTripId);
  };

  const handleDeleteMember = async (memberId: string) => {
    await api.deleteMember(selectedTripId, memberId);
    await loadTripExpenses(selectedTripId);
  };

  const handleAddExpense = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    const amt = Number(expAmount);
    if (!amt || amt <= 0) {
      setError('Enter a valid positive amount.');
      return;
    }
    try {
      const payload: Record<string, unknown> = {
        title: expTitle,
        category_id: expCategory,
        amount_inr: amt,
        paid_by_member_id: paidBy,
        split_method: splitMethod,
        expense_date: expDate,
      };
      if (splitMethod === 'custom') {
        payload.custom_shares = members.map((m) => ({
          member_id: m.id,
          share_amount_inr: Number(customShares[m.id] || 0),
        }));
      }
      await api.createExpense(selectedTripId, payload);
      setExpTitle('');
      setExpAmount('');
      setCustomShares({});
      await loadTripExpenses(selectedTripId);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to record expense');
    }
  };

  const handleRecordSettlement = async (fromId: string, toId: string, amount: number) => {
    await api.recordSettlement(selectedTripId, {
      from_member_id: fromId,
      to_member_id: toId,
      amount_inr: amount,
      settled_date: new Date().toISOString().slice(0, 10),
    });
    await loadTripExpenses(selectedTripId);
  };

  if (loading) return <LoadingState message="Loading group expenses..." />;
  if (trips.length === 0) {
    return (
      <EmptyState
        title="No Saved Trips Found"
        description="Create and save a trip first to manage group members, split expenses, and compare against budget."
        action={
          <Link to="/planner" className="px-4 py-2 rounded-xl bg-saffron-600 text-white text-sm font-semibold">
            Open Smart Planner
          </Link>
        }
      />
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Group Expense Splitter & Actual Tracker</h1>
          <p className="text-sm text-slate-600 mt-1">
            One unified system: split group costs equally or custom, see who owes whom, and compare actuals vs budget.
          </p>
        </div>
        <select
          value={selectedTripId}
          onChange={(e) => setSelectedTripId(e.target.value)}
          className="px-3 py-2 rounded-xl border border-slate-300 bg-white text-sm font-medium"
        >
          {trips.map((t) => (
            <option key={t.id} value={t.id}>
              {t.title} ({t.start_date})
            </option>
          ))}
        </select>
      </div>

      {error && <ErrorAlert message={error} />}

      {/* Group Members & Add Expense */}
      <div className="grid lg:grid-cols-12 gap-6">
        <div className="lg:col-span-4 space-y-6">
          <div className="bg-white rounded-2xl p-5 border border-slate-200 space-y-4">
            <h2 className="font-bold text-slate-900 flex items-center gap-2 text-sm">
              <Users className="w-4 h-4 text-saffron-600" /> Group Members ({members.length})
            </h2>
            <form onSubmit={handleAddMember} className="flex gap-2">
              <input
                type="text"
                value={newMemberName}
                onChange={(e) => setNewMemberName(e.target.value)}
                placeholder="Member name..."
                className="flex-1 px-3 py-1.5 rounded-xl border border-slate-300 text-sm"
              />
              <button type="submit" className="px-3 py-1.5 rounded-xl bg-slate-900 text-white text-xs font-semibold">
                Add
              </button>
            </form>
            <div className="space-y-1.5">
              {members.map((m) => (
                <div key={m.id} className="flex items-center justify-between px-3 py-2 rounded-xl bg-slate-50 text-xs">
                  <span className="font-semibold text-slate-800">{m.name}</span>
                  <button onClick={() => handleDeleteMember(m.id)} className="text-slate-400 hover:text-red-600">
                    <Trash2 className="w-3.5 h-3.5" />
                  </button>
                </div>
              ))}
            </div>
          </div>

          {/* Record Expense */}
          <form onSubmit={handleAddExpense} className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
            <h2 className="font-bold text-slate-900 flex items-center gap-2 text-sm">
              <Plus className="w-4 h-4 text-saffron-600" /> Record Expense
            </h2>
            <input
              type="text"
              required
              value={expTitle}
              onChange={(e) => setExpTitle(e.target.value)}
              placeholder="Expense description (e.g. Hotel Stay)"
              className="w-full px-3 py-2 rounded-xl border border-slate-300 text-sm"
            />
            <div className="grid grid-cols-2 gap-2">
              <select
                value={expCategory}
                onChange={(e) => setExpCategory(e.target.value)}
                className="px-2.5 py-2 rounded-xl border border-slate-300 text-xs bg-white"
              >
                {EXPENSE_CATEGORIES.map((c) => (
                  <option key={c.id} value={c.id}>
                    {c.label}
                  </option>
                ))}
              </select>
              <input
                type="number"
                required
                min={1}
                step="0.01"
                value={expAmount}
                onChange={(e) => setExpAmount(e.target.value)}
                placeholder="Amount (₹)"
                className="px-3 py-2 rounded-xl border border-slate-300 text-sm"
              />
            </div>
            <div className="grid grid-cols-2 gap-2">
              <select
                value={paidBy}
                onChange={(e) => setPaidBy(e.target.value)}
                className="px-2.5 py-2 rounded-xl border border-slate-300 text-xs bg-white"
              >
                <option value="">Paid by...</option>
                {members.map((m) => (
                  <option key={m.id} value={m.id}>
                    {m.name}
                  </option>
                ))}
              </select>
              <input
                type="date"
                value={expDate}
                onChange={(e) => setExpDate(e.target.value)}
                className="px-2.5 py-2 rounded-xl border border-slate-300 text-xs"
              />
            </div>

            <div className="flex gap-2 text-xs">
              <button
                type="button"
                onClick={() => setSplitMethod('equal')}
                className={`flex-1 py-1.5 rounded-lg border font-semibold ${
                  splitMethod === 'equal' ? 'bg-saffron-600 text-white border-saffron-600' : 'bg-slate-50 text-slate-700'
                }`}
              >
                Equal Split
              </button>
              <button
                type="button"
                onClick={() => setSplitMethod('custom')}
                className={`flex-1 py-1.5 rounded-lg border font-semibold ${
                  splitMethod === 'custom' ? 'bg-saffron-600 text-white border-saffron-600' : 'bg-slate-50 text-slate-700'
                }`}
              >
                Custom Split
              </button>
            </div>

            {splitMethod === 'custom' && members.length > 0 && (
              <div className="space-y-1.5 pt-1">
                {members.map((m) => (
                  <div key={m.id} className="flex items-center justify-between gap-2 text-xs">
                    <span>{m.name}</span>
                    <input
                      type="number"
                      min={0}
                      step="0.01"
                      value={customShares[m.id] || ''}
                      onChange={(e) => setCustomShares({ ...customShares, [m.id]: e.target.value })}
                      placeholder="₹ share"
                      className="w-24 px-2 py-1 rounded border border-slate-300 text-right"
                    />
                  </div>
                ))}
              </div>
            )}

            <button
              type="submit"
              disabled={members.length === 0}
              className="w-full py-2.5 rounded-xl bg-saffron-600 hover:bg-saffron-700 text-white text-sm font-semibold disabled:opacity-50"
            >
              Save Expense
            </button>
          </form>
        </div>

        {/* Right: Balances, Settlements, Budget vs Actual, Expense Log */}
        <div className="lg:col-span-8 space-y-6">
          {summary && (
            <>
              <div className="grid sm:grid-cols-3 gap-4">
                <div className="bg-white rounded-2xl p-4 border border-slate-200">
                  <div className="text-xs text-slate-500">Estimated Trip Budget</div>
                  <div className="text-xl font-bold text-slate-900 mt-1">
                    ₹{summary.total_estimated_budget_inr.toLocaleString('en-IN')}
                  </div>
                </div>
                <div className="bg-white rounded-2xl p-4 border border-slate-200">
                  <div className="text-xs text-slate-500">Actual Group Spending</div>
                  <div className="text-xl font-bold text-blue-700 mt-1">
                    ₹{summary.total_actual_spent_inr.toLocaleString('en-IN')}
                  </div>
                </div>
                <div className="bg-white rounded-2xl p-4 border border-slate-200">
                  <div className="text-xs text-slate-500">Remaining vs Estimate</div>
                  <div className={`text-xl font-bold mt-1 ${summary.variance_inr >= 0 ? 'text-emerald-700' : 'text-red-600'}`}>
                    ₹{summary.variance_inr.toLocaleString('en-IN')}
                  </div>
                </div>
              </div>

              {/* Member Balances & Who Owes Whom */}
              <div className="grid md:grid-cols-2 gap-4">
                <div className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
                  <h3 className="font-bold text-slate-900 text-sm">Member Net Balances</h3>
                  {summary.member_balances.length === 0 ? (
                    <p className="text-xs text-slate-500">Add members to track balances.</p>
                  ) : (
                    <div className="space-y-2 text-xs">
                      {summary.member_balances.map((mb) => (
                        <div key={mb.member_id} className="flex items-center justify-between p-2.5 rounded-xl bg-slate-50">
                          <div>
                            <div className="font-bold text-slate-900">{mb.member_name}</div>
                            <div className="text-slate-500">
                              Paid ₹{mb.total_paid_inr} • Share ₹{mb.total_share_inr}
                            </div>
                          </div>
                          <span className={`font-bold ${mb.net_balance_inr >= 0 ? 'text-emerald-700' : 'text-red-600'}`}>
                            {mb.net_balance_inr >= 0 ? `+₹${mb.net_balance_inr}` : `-₹${Math.abs(mb.net_balance_inr)}`}
                          </span>
                        </div>
                      ))}
                    </div>
                  )}
                </div>

                <div className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
                  <h3 className="font-bold text-slate-900 text-sm flex items-center gap-1.5">
                    <ArrowRightLeft className="w-4 h-4 text-saffron-600" /> Who Owes Whom
                  </h3>
                  {summary.suggested_settlements.length === 0 ? (
                    <p className="text-xs text-emerald-700 flex items-center gap-1.5">
                      <CheckCircle2 className="w-4 h-4" /> All group balances are settled!
                    </p>
                  ) : (
                    <div className="space-y-2 text-xs">
                      {summary.suggested_settlements.map((s, idx) => (
                        <div key={idx} className="flex items-center justify-between p-2.5 rounded-xl bg-amber-50 border border-amber-100">
                          <span>
                            <strong>{s.from_member_name}</strong> owes <strong>{s.to_member_name}</strong>{' '}
                            <span className="font-bold text-amber-900">₹{s.amount_inr}</span>
                          </span>
                          <button
                            onClick={() => handleRecordSettlement(s.from_member_id, s.to_member_id, s.amount_inr)}
                            className="px-2.5 py-1 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white font-semibold"
                          >
                            Settle
                          </button>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              </div>

              {/* Category Estimated vs Actual */}
              <div className="bg-white rounded-2xl border border-slate-200 overflow-hidden">
                <div className="px-5 py-3.5 border-b border-slate-200 font-bold text-sm text-slate-900">
                  Estimated Budget vs Actual Spending by Category
                </div>
                <table className="w-full text-xs">
                  <thead className="bg-slate-50 text-slate-500">
                    <tr>
                      <th className="text-left px-5 py-2.5">Category</th>
                      <th className="text-right px-5 py-2.5">Estimated</th>
                      <th className="text-right px-5 py-2.5">Actual</th>
                      <th className="text-right px-5 py-2.5">Variance</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-100">
                    {summary.category_comparison.map((row) => (
                      <tr key={row.category_id}>
                        <td className="px-5 py-2.5 font-medium text-slate-800">{row.label}</td>
                        <td className="px-5 py-2.5 text-right">₹{row.estimated_inr.toLocaleString('en-IN')}</td>
                        <td className="px-5 py-2.5 text-right font-semibold">₹{row.actual_inr.toLocaleString('en-IN')}</td>
                        <td className={`px-5 py-2.5 text-right font-semibold ${row.variance_inr >= 0 ? 'text-emerald-700' : 'text-red-600'}`}>
                          ₹{row.variance_inr.toLocaleString('en-IN')}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </>
          )}

          {/* Recorded Expenses List */}
          <div className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
            <h3 className="font-bold text-slate-900 text-sm">Recorded Expenses ({expenses.length})</h3>
            {expenses.length === 0 ? (
              <p className="text-xs text-slate-500">No expenses recorded yet.</p>
            ) : (
              <div className="space-y-2">
                {expenses.map((e) => (
                  <div key={e.id} className="flex items-center justify-between p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs">
                    <div>
                      <div className="font-bold text-slate-900">{e.title}</div>
                      <div className="text-slate-500">
                        Paid by {e.paid_by_name} • {e.expense_date} • {e.split_method} split
                      </div>
                    </div>
                    <div className="flex items-center gap-3">
                      <span className="font-bold text-slate-900 text-sm">₹{e.amount_inr.toLocaleString('en-IN')}</span>
                      <button
                        onClick={async () => {
                          await api.deleteExpense(selectedTripId, e.id);
                          await loadTripExpenses(selectedTripId);
                        }}
                        className="text-slate-400 hover:text-red-600"
                      >
                        <Trash2 className="w-4 h-4" />
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
