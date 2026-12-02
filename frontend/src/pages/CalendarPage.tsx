import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Calendar as CalendarIcon, AlertTriangle, ChevronLeft, ChevronRight } from 'lucide-react';
import { api } from '../api/client';
import type { CalendarEvent } from '../types';
import { EmptyState, LoadingState } from '../components/StatusWidgets';

export const CalendarPage: React.FC = () => {
  const [events, setEvents] = useState<CalendarEvent[]>([]);
  const [currentMonth, setCurrentMonth] = useState(() => new Date().toISOString().slice(0, 7));
  const [selectedEvent, setSelectedEvent] = useState<CalendarEvent | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    api
      .getCalendarEvents()
      .then((res) => {
        setEvents(res.events);
        if (res.events.length > 0 && !selectedEvent) {
          setSelectedEvent(res.events[0]);
        }
      })
      .finally(() => setLoading(false));
  }, []);

  const shiftMonth = (delta: number) => {
    const [y, m] = currentMonth.split('-').map(Number);
    const dt = new Date(y, m - 1 + delta, 1);
    setCurrentMonth(`${dt.getFullYear()}-${String(dt.getMonth() + 1).padStart(2, '0')}`);
  };

  if (loading) return <LoadingState message="Loading travel calendar..." />;

  const monthEvents = events.filter(
    (e) => e.start_date.slice(0, 7) <= currentMonth && e.end_date.slice(0, 7) >= currentMonth
  );

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Travel Calendar</h1>
          <p className="text-sm text-slate-600 mt-1">
            Upcoming and past trips with automatic date overlap detection.
          </p>
        </div>

        <div className="flex items-center gap-2 bg-white border border-slate-200 rounded-xl px-3 py-1.5">
          <button onClick={() => shiftMonth(-1)} className="p-1 hover:bg-slate-100 rounded">
            <ChevronLeft className="w-4 h-4" />
          </button>
          <span className="text-sm font-bold text-slate-900 min-w-[90px] text-center">{currentMonth}</span>
          <button onClick={() => shiftMonth(1)} className="p-1 hover:bg-slate-100 rounded">
            <ChevronRight className="w-4 h-4" />
          </button>
        </div>
      </div>

      {events.length === 0 ? (
        <EmptyState
          title="No Trips Scheduled"
          description="Create a trip in the Smart Trip Planner to view it on your Travel Calendar."
          action={
            <Link to="/planner" className="px-4 py-2 rounded-xl bg-saffron-600 text-white text-sm font-semibold">
              Plan a Trip
            </Link>
          }
        />
      ) : (
        <div className="grid lg:grid-cols-12 gap-6">
          <div className="lg:col-span-7 space-y-4">
            <div className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
              <h2 className="font-bold text-sm text-slate-900">
                Trips in {currentMonth} ({monthEvents.length})
              </h2>
              {monthEvents.length === 0 ? (
                <p className="text-xs text-slate-500">No trips scheduled for {currentMonth}. Use arrows above to browse other months, or select from all trips below.</p>
              ) : (
                <div className="space-y-2.5">
                  {monthEvents.map((ev) => (
                    <div
                      key={ev.trip_id}
                      onClick={() => setSelectedEvent(ev)}
                      className={`cursor-pointer p-3.5 rounded-xl border transition-all ${
                        selectedEvent?.trip_id === ev.trip_id
                          ? 'border-saffron-500 bg-saffron-50/40'
                          : 'border-slate-200 hover:bg-slate-50'
                      }`}
                    >
                      <div className="flex items-center justify-between gap-2">
                        <span className="font-bold text-sm text-slate-900">{ev.title}</span>
                        <div className="flex items-center gap-1.5">
                          {ev.has_overlap && (
                            <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-amber-100 text-amber-900 text-[11px] font-semibold">
                              <AlertTriangle className="w-3 h-3" /> Overlap
                            </span>
                          )}
                          <span className="px-2 py-0.5 rounded-full bg-slate-100 text-slate-700 text-[11px] font-semibold">
                            {ev.event_type}
                          </span>
                        </div>
                      </div>
                      <div className="text-xs text-slate-600 mt-1">
                        {ev.start_date} → {ev.end_date} ({ev.duration_days} days)
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>

            <div className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
              <h2 className="font-bold text-sm text-slate-900">All Saved Trips Chronological ({events.length})</h2>
              <div className="space-y-2">
                {events.map((ev) => (
                  <button
                    key={ev.trip_id}
                    onClick={() => {
                      setSelectedEvent(ev);
                      setCurrentMonth(ev.start_date.slice(0, 7));
                    }}
                    className="w-full text-left p-3 rounded-xl border border-slate-200 hover:bg-slate-50 flex items-center justify-between text-xs"
                  >
                    <div>
                      <span className="font-bold text-slate-900">{ev.title}</span>
                      <span className="text-slate-500 ml-2">
                        ({ev.start_date} to {ev.end_date})
                      </span>
                    </div>
                    {ev.has_overlap && <AlertTriangle className="w-4 h-4 text-amber-600" />}
                  </button>
                ))}
              </div>
            </div>
          </div>

          <div className="lg:col-span-5">
            {selectedEvent && (
              <div className="bg-white rounded-2xl p-6 border border-slate-200 space-y-4 sticky top-24">
                <div className="flex items-center gap-2 text-saffron-700 text-xs font-bold uppercase">
                  <CalendarIcon className="w-4 h-4" /> Selected Trip Details
                </div>
                <h2 className="text-xl font-bold text-slate-900">{selectedEvent.title}</h2>
                {selectedEvent.has_overlap && (
                  <div className="rounded-xl bg-amber-50 border border-amber-200 p-3 text-xs text-amber-900 flex items-start gap-2">
                    <AlertTriangle className="w-4 h-4 shrink-0 mt-0.5" />
                    <div>
                      <strong>Date Overlap Detected:</strong> This trip overlaps with {selectedEvent.overlapping_trip_ids.length} other saved trip(s).
                    </div>
                  </div>
                )}
                <div className="space-y-2 text-xs text-slate-700">
                  <p><strong>Dates:</strong> {selectedEvent.start_date} to {selectedEvent.end_date} ({selectedEvent.duration_days} days)</p>
                  <p><strong>Starting From:</strong> {selectedEvent.starting_location}</p>
                  <p><strong>Travellers:</strong> {selectedEvent.travellers_count}</p>
                  <p><strong>Destinations:</strong> {selectedEvent.destinations.join(', ')}</p>
                </div>
                <div className="pt-2 flex gap-2">
                  <Link
                    to={`/trips?selected=${selectedEvent.trip_id}`}
                    className="flex-1 text-center py-2 rounded-xl bg-slate-900 text-white text-xs font-semibold"
                  >
                    Open in My Trips
                  </Link>
                  <a
                    href={api.getTripPdfUrl(selectedEvent.trip_id)}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="flex-1 text-center py-2 rounded-xl bg-saffron-600 text-white text-xs font-semibold"
                  >
                    Download PDF
                  </a>
                </div>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
};
