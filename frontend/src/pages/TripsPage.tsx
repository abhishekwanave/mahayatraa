import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Calendar,
  Copy,
  Trash2,
  FileText,
  Wallet,
  Users,
  CheckSquare,
  MapPin,
  RefreshCw,
  CheckCircle2,
} from 'lucide-react';
import { api } from '../api/client';
import type { Trip } from '../types';
import { ConfirmModal, EmptyState, ErrorAlert, LoadingState } from '../components/StatusWidgets';

export const TripsPage: React.FC = () => {
  const [trips, setTrips] = useState<Trip[]>([]);
  const [filterStatus, setFilterStatus] = useState<string>('');
  const [selectedTrip, setSelectedTrip] = useState<Trip | null>(null);
  const [deleteTarget, setDeleteTarget] = useState<Trip | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const loadTrips = async () => {
    setLoading(true);
    setError('');
    try {
      const data = await api.getTrips(filterStatus);
      setTrips(data);
      if (data.length > 0 && (!selectedTrip || !data.some((t) => t.id === selectedTrip.id))) {
        setSelectedTrip(data[0]);
      } else if (data.length === 0) {
        setSelectedTrip(null);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load trips');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadTrips();
  }, [filterStatus]);

  const handleDuplicate = async (tripId: string) => {
    const dup = await api.duplicateTrip(tripId);
    await loadTrips();
    setSelectedTrip(dup);
  };

  const handleMarkStatus = async (trip: Trip, status: string) => {
    const updated = await api.updateTrip(trip.id, { status });
    setTrips((prev) => prev.map((t) => (t.id === updated.id ? updated : t)));
    setSelectedTrip(updated);
  };

  const handleRegenerate = async (tripId: string) => {
    const updated = await api.regenerateTrip(tripId);
    setTrips((prev) => prev.map((t) => (t.id === updated.id ? updated : t)));
    setSelectedTrip(updated);
  };

  const handleDeleteConfirm = async () => {
    if (!deleteTarget) return;
    await api.deleteTrip(deleteTarget.id);
    setDeleteTarget(null);
    await loadTrips();
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">My Trips</h1>
          <p className="text-sm text-slate-600 mt-1">Manage upcoming, active, and completed Maharashtra trips saved in SQLite.</p>
        </div>
        <div className="flex items-center gap-2">
          {['', 'upcoming', 'completed'].map((st) => (
            <button
              key={st || 'all'}
              onClick={() => setFilterStatus(st)}
              className={`px-3 py-1.5 rounded-xl text-xs font-semibold border ${
                filterStatus === st
                  ? 'bg-slate-900 text-white border-slate-900'
                  : 'bg-white text-slate-600 border-slate-200 hover:bg-slate-50'
              }`}
            >
              {st ? st.charAt(0).toUpperCase() + st.slice(1) : 'All Trips'}
            </button>
          ))}
          <Link
            to="/planner"
            className="px-4 py-1.5 rounded-xl bg-saffron-600 hover:bg-saffron-700 text-white text-xs font-semibold"
          >
            + Plan New Trip
          </Link>
        </div>
      </div>

      {error && <ErrorAlert message={error} onRetry={loadTrips} />}

      {loading ? (
        <LoadingState message="Loading saved trips..." />
      ) : trips.length === 0 ? (
        <EmptyState
          title="No trips saved yet"
          description="Use the Smart Trip Planner to create and save your first Maharashtra trip itinerary."
          action={
            <Link to="/planner" className="px-4 py-2 rounded-xl bg-saffron-600 text-white text-sm font-semibold">
              Open Smart Planner
            </Link>
          }
        />
      ) : (
        <div className="grid lg:grid-cols-12 gap-6">
          <div className="lg:col-span-5 space-y-3">
            {trips.map((t) => (
              <div
                key={t.id}
                onClick={() => setSelectedTrip(t)}
                className={`cursor-pointer rounded-2xl p-4 border transition-all bg-white ${
                  selectedTrip?.id === t.id ? 'border-saffron-500 ring-2 ring-saffron-100' : 'border-slate-200 hover:border-slate-300'
                }`}
              >
                <div className="flex items-start justify-between gap-2">
                  <div>
                    <h3 className="font-bold text-slate-900">{t.title}</h3>
                    <p className="text-xs text-slate-500 flex items-center gap-1 mt-0.5">
                      <MapPin className="w-3.5 h-3.5" /> From {t.starting_location}
                    </p>
                  </div>
                  <span
                    className={`px-2 py-0.5 rounded-full text-[11px] font-semibold ${
                      t.status === 'completed' ? 'bg-emerald-50 text-emerald-700' : 'bg-blue-50 text-blue-700'
                    }`}
                  >
                    {t.status}
                  </span>
                </div>
                <div className="mt-3 flex flex-wrap items-center justify-between gap-2 text-xs text-slate-600">
                  <span className="flex items-center gap-1">
                    <Calendar className="w-3.5 h-3.5" /> {t.start_date} ({t.duration_days}d)
                  </span>
                  <span className="font-semibold text-slate-900">
                    Est. ₹{(t.budget?.total_estimated_inr || 0).toLocaleString('en-IN')}
                  </span>
                </div>
              </div>
            ))}
          </div>

          {selectedTrip && (
            <div className="lg:col-span-7 bg-white rounded-2xl p-6 border border-slate-200 space-y-5 h-fit">
              <div className="flex flex-wrap items-start justify-between gap-3">
                <div>
                  <h2 className="text-xl font-bold text-slate-900">{selectedTrip.title}</h2>
                  <p className="text-xs text-slate-500 mt-0.5">
                    {selectedTrip.start_date} to {selectedTrip.end_date} • {selectedTrip.travellers_count} traveller(s) • {selectedTrip.travel_mode}
                  </p>
                </div>
                <div className="flex flex-wrap gap-2">
                  <button
                    onClick={() => handleMarkStatus(selectedTrip, selectedTrip.status === 'completed' ? 'upcoming' : 'completed')}
                    className="inline-flex items-center gap-1 px-3 py-1.5 rounded-lg border border-slate-200 text-xs font-semibold hover:bg-slate-50"
                  >
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600" />
                    {selectedTrip.status === 'completed' ? 'Mark Upcoming' : 'Mark Completed'}
                  </button>
                  <button
                    onClick={() => handleDuplicate(selectedTrip.id)}
                    className="inline-flex items-center gap-1 px-3 py-1.5 rounded-lg border border-slate-200 text-xs font-semibold hover:bg-slate-50"
                  >
                    <Copy className="w-3.5 h-3.5" /> Duplicate
                  </button>
                  <button
                    onClick={() => handleRegenerate(selectedTrip.id)}
                    className="inline-flex items-center gap-1 px-3 py-1.5 rounded-lg border border-slate-200 text-xs font-semibold hover:bg-slate-50"
                  >
                    <RefreshCw className="w-3.5 h-3.5" /> Regenerate
                  </button>
                  <button
                    onClick={() => setDeleteTarget(selectedTrip)}
                    className="inline-flex items-center gap-1 px-3 py-1.5 rounded-lg bg-red-50 text-red-700 text-xs font-semibold hover:bg-red-100"
                  >
                    <Trash2 className="w-3.5 h-3.5" /> Delete
                  </button>
                </div>
              </div>

              <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
                <Link
                  to={`/budget?trip=${selectedTrip.id}`}
                  className="flex items-center justify-center gap-1.5 p-2.5 rounded-xl bg-slate-50 hover:bg-saffron-50 border border-slate-200 text-xs font-semibold"
                >
                  <Wallet className="w-3.5 h-3.5 text-saffron-600" /> Budget
                </Link>
                <Link
                  to={`/expenses?trip=${selectedTrip.id}`}
                  className="flex items-center justify-center gap-1.5 p-2.5 rounded-xl bg-slate-50 hover:bg-saffron-50 border border-slate-200 text-xs font-semibold"
                >
                  <Users className="w-3.5 h-3.5 text-saffron-600" /> Expenses
                </Link>
                <Link
                  to={`/checklists?trip=${selectedTrip.id}`}
                  className="flex items-center justify-center gap-1.5 p-2.5 rounded-xl bg-slate-50 hover:bg-saffron-50 border border-slate-200 text-xs font-semibold"
                >
                  <CheckSquare className="w-3.5 h-3.5 text-saffron-600" /> Checklist
                </Link>
                <a
                  href={api.getTripPdfUrl(selectedTrip.id)}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-center justify-center gap-1.5 p-2.5 rounded-xl bg-slate-900 text-white text-xs font-semibold hover:bg-slate-800"
                >
                  <FileText className="w-3.5 h-3.5" /> Export PDF
                </a>
              </div>

              <div>
                <h3 className="text-sm font-bold text-slate-900 mb-2">Destinations</h3>
                <div className="flex flex-wrap gap-2">
                  {selectedTrip.destinations.map((d) => (
                    <Link
                      key={d.destination_id}
                      to={`/explore/${d.destination_id}`}
                      className="px-3 py-1 rounded-full bg-saffron-50 text-saffron-800 text-xs font-semibold border border-saffron-100 hover:bg-saffron-100"
                    >
                      {d.name} ({d.district})
                    </Link>
                  ))}
                </div>
              </div>

              <div>
                <h3 className="text-sm font-bold text-slate-900 mb-2">Saved Day-Wise Itinerary</h3>
                <div className="space-y-2">
                  {selectedTrip.itinerary_items.map((item, idx) => (
                    <div key={idx} className="rounded-xl bg-slate-50 p-3 border border-slate-200 text-xs">
                      <div className="font-bold text-slate-900">
                        Day {item.day_number} • {item.time_slot} — {item.title} ({item.duration_hours} hrs)
                      </div>
                      {item.notes && <p className="text-slate-600 mt-1">{item.notes}</p>}
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}
        </div>
      )}

      <ConfirmModal
        open={Boolean(deleteTarget)}
        title="Delete Trip?"
        message={`Are you sure you want to permanently delete "${deleteTarget?.title}" along with its itinerary, expenses, and checklist?`}
        confirmLabel="Delete Trip"
        onConfirm={handleDeleteConfirm}
        onCancel={() => setDeleteTarget(null)}
      />
    </div>
  );
};
