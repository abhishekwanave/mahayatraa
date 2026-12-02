import React, { useEffect, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { AlertTriangle, ShieldCheck, Wallet } from 'lucide-react';
import { api } from '../api/client';
import type { Trip } from '../types';
import { EmptyState, LoadingState } from '../components/StatusWidgets';

export const BudgetPage: React.FC = () => {
  const [searchParams] = useSearchParams();
  const [trips, setTrips] = useState<Trip[]>([]);
  const [selectedId, setSelectedId] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api
      .getTrips()
      .then((list) => {
        setTrips(list);
        const paramId = searchParams.get('trip');
        if (paramId && list.some((t) => t.id === paramId)) {
          setSelectedId(paramId);
        } else if (list.length > 0) {
          setSelectedId(list[0].id);
        }
      })
      .finally(() => setLoading(false));
  }, [searchParams]);

  if (loading) return <LoadingState message="Loading trip budgets..." />;
  if (trips.length === 0) {
    return (
      <EmptyState
        title="No Saved Trips Found"
        description="Plan and save a trip first to inspect its 6-category budget breakdown."
        action={
          <Link to="/planner" className="px-4 py-2 rounded-xl bg-saffron-600 text-white text-sm font-semibold">
            Open Smart Planner
          </Link>
        }
      />
    );
  }

  const trip = trips.find((t) => t.id === selectedId) || trips[0];
  const b = trip.budget;

  const categories = b
    ? [
        { key: 'transportation', label: 'Transportation', amount: b.transportation_inr },
        { key: 'accommodation', label: 'Accommodation', amount: b.accommodation_inr },
        { key: 'food', label: 'Food & Dining', amount: b.food_inr },
        { key: 'entry_fees', label: 'Entry Fees & Permits', amount: b.entry_fees_inr },
        { key: 'activities', label: 'Activities & Guides', amount: b.activities_inr },
        { key: 'miscellaneous', label: 'Miscellaneous', amount: b.miscellaneous_inr },
      ]
    : [];

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Budget Calculator</h1>
          <p className="text-sm text-slate-600 mt-1">
            Transparent 6-category breakdown separating verified government entry fees from estimated travel costs.
          </p>
        </div>
        <select
          value={trip.id}
          onChange={(e) => setSelectedId(e.target.value)}
          className="px-3 py-2 rounded-xl border border-slate-300 bg-white text-sm font-medium"
        >
          {trips.map((t) => (
            <option key={t.id} value={t.id}>
              {t.title} ({t.start_date})
            </option>
          ))}
        </select>
      </div>

      {b && (
        <>
          <div className="grid sm:grid-cols-4 gap-4">
            <div className="bg-white rounded-2xl p-5 border border-slate-200">
              <div className="text-xs text-slate-500">Total Estimated Budget</div>
              <div className="text-2xl font-extrabold text-slate-900 mt-1">₹{b.total_estimated_inr.toLocaleString('en-IN')}</div>
            </div>
            <div className="bg-white rounded-2xl p-5 border border-slate-200">
              <div className="text-xs text-slate-500">Per-Person Estimate</div>
              <div className="text-2xl font-extrabold text-saffron-700 mt-1">₹{b.per_person_inr.toLocaleString('en-IN')}</div>
            </div>
            <div className="bg-white rounded-2xl p-5 border border-slate-200">
              <div className="text-xs text-slate-500">Actual Spent (Group Expenses)</div>
              <div className="text-2xl font-extrabold text-blue-700 mt-1">₹{b.actual_spent_inr.toLocaleString('en-IN')}</div>
            </div>
            <div className="bg-white rounded-2xl p-5 border border-slate-200">
              <div className="text-xs text-slate-500">Remaining Budget</div>
              <div className={`text-2xl font-extrabold mt-1 ${b.remaining_budget_inr >= 0 ? 'text-emerald-700' : 'text-red-600'}`}>
                ₹{b.remaining_budget_inr.toLocaleString('en-IN')}
              </div>
            </div>
          </div>

          <div className="bg-white rounded-2xl border border-slate-200 overflow-hidden">
            <div className="px-6 py-4 border-b border-slate-200 flex items-center justify-between">
              <h2 className="font-bold text-slate-900 flex items-center gap-2">
                <Wallet className="w-4 h-4 text-saffron-600" /> Category-Wise Breakdown
              </h2>
              <span className="text-xs text-slate-500">
                Distance basis: {b.breakdown_metadata?.distance_km} km ({b.breakdown_metadata?.distance_source?.replace('_', ' ')})
              </span>
            </div>
            <table className="w-full text-sm">
              <thead className="bg-slate-50 text-xs text-slate-500 uppercase">
                <tr>
                  <th className="text-left px-6 py-3">Category</th>
                  <th className="text-left px-6 py-3">Data Status</th>
                  <th className="text-right px-6 py-3">Estimated Cost (INR)</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {categories.map((c) => {
                  const status = b.breakdown_metadata?.estimation_status?.[c.key] || 'estimated';
                  return (
                    <tr key={c.key}>
                      <td className="px-6 py-3.5 font-medium text-slate-900">{c.label}</td>
                      <td className="px-6 py-3.5">
                        <span
                          className={`px-2 py-0.5 rounded-full text-xs font-semibold ${
                            status.startsWith('verified')
                              ? 'bg-emerald-50 text-emerald-700'
                              : 'bg-slate-100 text-slate-700'
                          }`}
                        >
                          {status.replace('_', ' ')}
                        </span>
                      </td>
                      <td className="px-6 py-3.5 text-right font-semibold text-slate-900">
                        ₹{c.amount.toLocaleString('en-IN')}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>

          <div className="grid md:grid-cols-2 gap-6">
            <div className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
              <h3 className="font-bold text-slate-900 flex items-center gap-2 text-sm">
                <ShieldCheck className="w-4 h-4 text-emerald-600" /> Verified Entry Fees Included
              </h3>
              {b.breakdown_metadata?.entry_fee_verification?.verified_sites?.length ? (
                <ul className="space-y-2 text-xs">
                  {b.breakdown_metadata.entry_fee_verification.verified_sites.map((s) => (
                    <li key={s.destination_id} className="p-2.5 rounded-xl bg-emerald-50 border border-emerald-100">
                      <div className="font-bold text-emerald-900">
                        {s.destination_name}: ₹{s.indian_adult_inr}/person (Group: ₹{s.total_for_group_inr})
                      </div>
                      <div className="text-emerald-800 mt-0.5">{s.notes}</div>
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="text-xs text-slate-500">No verified fixed ticket fees on this trip.</p>
              )}
            </div>

            <div className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
              <h3 className="font-bold text-slate-900 flex items-center gap-2 text-sm">
                <AlertTriangle className="w-4 h-4 text-amber-600" /> Unverified Entry Fees (Never Treated as Free)
              </h3>
              {b.breakdown_metadata?.entry_fee_verification?.unverified_sites?.length ? (
                <ul className="space-y-2 text-xs">
                  {b.breakdown_metadata.entry_fee_verification.unverified_sites.map((s) => (
                    <li key={s.destination_id} className="p-2.5 rounded-xl bg-amber-50 border border-amber-100">
                      <div className="font-bold text-amber-900">{s.destination_name}</div>
                      <div className="text-amber-800 mt-0.5">{s.notes}</div>
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="text-xs text-slate-500">All destination entry fees on this trip are verified.</p>
              )}
            </div>
          </div>
        </>
      )}
    </div>
  );
};
