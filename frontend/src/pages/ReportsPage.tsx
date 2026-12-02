import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { FileText, Download, CheckCircle2 } from 'lucide-react';
import { api } from '../api/client';
import type { Trip } from '../types';
import { EmptyState, LoadingState } from '../components/StatusWidgets';

export const ReportsPage: React.FC = () => {
  const [trips, setTrips] = useState<Trip[]>([]);
  const [selectedId, setSelectedId] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api
      .getTrips()
      .then((list) => {
        setTrips(list);
        if (list.length > 0) setSelectedId(list[0].id);
      })
      .finally(() => setLoading(false));
  }, []);

  if (loading) return <LoadingState message="Loading saved trips for PDF generation..." />;
  if (trips.length === 0) {
    return (
      <EmptyState
        title="No Saved Trips Available"
        description="Save a trip in the Smart Trip Planner to generate a downloadable A4 PDF travel dossier."
        action={
          <Link to="/planner" className="px-4 py-2 rounded-xl bg-saffron-600 text-white text-sm font-semibold">
            Open Smart Planner
          </Link>
        }
      />
    );
  }

  const trip = trips.find((t) => t.id === selectedId) || trips[0];

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Travel Report Generator (PDF)</h1>
        <p className="text-sm text-slate-600 mt-1">
          Export an A4 ReportLab PDF dossier containing actual saved itinerary, destination overview, budget vs expenses, group balances, and verified official sources.
        </p>
      </div>

      <div className="bg-white rounded-2xl p-6 border border-slate-200 space-y-5 max-w-3xl">
        <div>
          <label className="block text-xs font-semibold text-slate-700 mb-1.5">Select Saved Trip</label>
          <select
            value={trip.id}
            onChange={(e) => setSelectedId(e.target.value)}
            className="w-full px-3 py-2.5 rounded-xl border border-slate-300 bg-white text-sm font-medium"
          >
            {trips.map((t) => (
              <option key={t.id} value={t.id}>
                {t.title} — {t.start_date} ({t.duration_days} days, {t.travellers_count} travellers)
              </option>
            ))}
          </select>
        </div>

        <div className="rounded-xl bg-slate-50 border border-slate-200 p-4 space-y-2 text-xs text-slate-700">
          <div className="font-bold text-sm text-slate-900 flex items-center gap-2">
            <FileText className="w-4 h-4 text-saffron-600" /> Included Sections in PDF
          </div>
          <ul className="grid sm:grid-cols-2 gap-1.5 pt-1">
            {[
              'Trip Title, Dates & Starting Location',
              'Day-Wise Scheduled Itinerary',
              'Destination Overviews & Entry Fee Status',
              'Estimated Budget vs Actual Expense Summary',
              'Group Expense Balances & Settlements',
              'Verified Official Source References',
            ].map((s) => (
              <li key={s} className="flex items-center gap-1.5">
                <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600 shrink-0" /> {s}
              </li>
            ))}
          </ul>
        </div>

        <a
          href={api.getTripPdfUrl(trip.id)}
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-saffron-600 hover:bg-saffron-700 text-white font-semibold text-sm shadow-sm"
        >
          <Download className="w-4 h-4" /> Download PDF Travel Report
        </a>
      </div>
    </div>
  );
};
