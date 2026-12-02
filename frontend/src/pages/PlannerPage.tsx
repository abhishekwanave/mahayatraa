import React, { useEffect, useState } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import { Calendar, MapPin, Users, Sparkles, Save, RefreshCw, Trash2, Plus } from 'lucide-react';
import { api } from '../api/client';
import type { BudgetBreakdown, DestinationSummary, ItineraryItem } from '../types';
import { ErrorAlert, LoadingState } from '../components/StatusWidgets';

const INTEREST_OPTIONS = ['heritage', 'trekking', 'nature', 'wildlife', 'beach', 'religious', 'murals', 'waterfalls'];

export const PlannerPage: React.FC = () => {
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();

  const [destinations, setDestinations] = useState<DestinationSummary[]>([]);
  const [loadingDests, setLoadingDests] = useState(true);

  const [title, setTitle] = useState('Maharashtra Discovery Trip');
  const [startingLocation, setStartingLocation] = useState('Pune, Maharashtra');
  const [selectedDestIds, setSelectedDestIds] = useState<string[]>([]);
  const [destSearch, setDestSearch] = useState('');
  const [startDate, setStartDate] = useState('2026-12-15');
  const [durationDays, setDurationDays] = useState(3);
  const [travellersCount, setTravellersCount] = useState(2);
  const [travelMode, setTravelMode] = useState('train');
  const [preferenceTier, setPreferenceTier] = useState('standard');
  const [interests, setInterests] = useState<string[]>(['heritage']);
  const [availableBudgetInr, setAvailableBudgetInr] = useState(25000);
  const [distanceOverride, setDistanceOverride] = useState<string>('');
  const [notes, setNotes] = useState('');

  const [previewItin, setPreviewItin] = useState<ItineraryItem[] | null>(null);
  const [previewBudget, setPreviewBudget] = useState<BudgetBreakdown | null>(null);
  const [previewDistance, setPreviewDistance] = useState<{ km: number; source: string } | null>(null);
  const [busy, setBusy] = useState(false);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    api
      .getDestinations()
      .then((list) => {
        setDestinations(list);
        const preDest = searchParams.get('dest');
        if (preDest && list.some((d) => d.id === preDest)) {
          setSelectedDestIds([preDest]);
          const found = list.find((d) => d.id === preDest);
          if (found) setTitle(`${found.name} Trip`);
        }
      })
      .finally(() => setLoadingDests(false));
  }, [searchParams]);

  const toggleDest = (id: string) => {
    setSelectedDestIds((prev) => (prev.includes(id) ? prev.filter((x) => x !== id) : [...prev, id]));
  };

  const toggleInterest = (tag: string) => {
    setInterests((prev) => (prev.includes(tag) ? prev.filter((x) => x !== tag) : [...prev, tag]));
  };

  const buildPayload = () => ({
    title,
    starting_location: startingLocation,
    destination_ids: selectedDestIds,
    start_date: startDate,
    duration_days: Number(durationDays),
    travellers_count: Number(travellersCount),
    travel_mode: travelMode,
    preference_tier: preferenceTier,
    interests,
    available_budget_inr: Number(availableBudgetInr) || 0,
    distance_estimate_km: distanceOverride ? Number(distanceOverride) : null,
    notes,
  });

  const handleGeneratePreview = async (e: React.FormEvent) => {
    e.preventDefault();
    if (selectedDestIds.length === 0) {
      setError('Select at least one Maharashtra destination.');
      return;
    }
    setError('');
    setBusy(true);
    try {
      const res = await api.previewTrip(buildPayload());
      setPreviewItin(res.itinerary_items);
      setPreviewBudget(res.budget);
      setPreviewDistance({ km: res.distance_estimate_km, source: res.distance_source });
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to generate itinerary');
    } finally {
      setBusy(false);
    }
  };

  const handleSaveTrip = async () => {
    if (selectedDestIds.length === 0) {
      setError('Select at least one destination before saving.');
      return;
    }
    setError('');
    setSaving(true);
    try {
      const saved = await api.createTrip(buildPayload());
      if (previewItin && previewItin.length > 0) {
        await api.updateTrip(saved.id, { itinerary_items: previewItin });
      }
      navigate(`/trips?selected=${saved.id}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to save trip');
    } finally {
      setSaving(false);
    }
  };

  const removeItinItem = (idx: number) => {
    if (!previewItin) return;
    setPreviewItin(previewItin.filter((_, i) => i !== idx));
  };

  const updateItinItemTitle = (idx: number, val: string) => {
    if (!previewItin) return;
    setPreviewItin(previewItin.map((item, i) => (i === idx ? { ...item, title: val } : item)));
  };

  const filteredDests = destinations.filter(
    (d) =>
      !destSearch.trim() ||
      d.name.toLowerCase().includes(destSearch.toLowerCase()) ||
      d.district.toLowerCase().includes(destSearch.toLowerCase())
  );

  if (loadingDests) return <LoadingState message="Loading destinations for trip planner..." />;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Smart Trip Planner</h1>
        <p className="text-sm text-slate-600 mt-1">
          Enter any starting city, town, or village in India, choose Maharashtra destinations, and generate a conflict-free day-wise itinerary.
        </p>
      </div>

      {error && <ErrorAlert message={error} />}

      <div className="grid lg:grid-cols-12 gap-6">
        <form onSubmit={handleGeneratePreview} className="lg:col-span-5 bg-white rounded-2xl p-5 border border-slate-200 space-y-4 h-fit">
          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Trip Title</label>
            <input
              type="text"
              required
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              className="w-full px-3 py-2 rounded-xl border border-slate-300 text-sm"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Starting Location (Anywhere in India)</label>
            <div className="relative">
              <MapPin className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
              <input
                type="text"
                required
                value={startingLocation}
                onChange={(e) => setStartingLocation(e.target.value)}
                placeholder="e.g. Bengaluru, Nagpur, Satara, Indore..."
                className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-300 text-sm"
              />
            </div>
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">
              Select Maharashtra Destinations ({selectedDestIds.length} selected)
            </label>
            <input
              type="text"
              value={destSearch}
              onChange={(e) => setDestSearch(e.target.value)}
              placeholder="Filter destinations..."
              className="w-full px-3 py-1.5 rounded-lg border border-slate-200 text-xs mb-2"
            />
            <div className="max-h-44 overflow-y-auto border border-slate-200 rounded-xl divide-y divide-slate-100">
              {filteredDests.map((d) => {
                const checked = selectedDestIds.includes(d.id);
                return (
                  <label
                    key={d.id}
                    className={`flex items-center justify-between px-3 py-2 text-xs cursor-pointer ${
                      checked ? 'bg-saffron-50 font-semibold text-saffron-900' : 'hover:bg-slate-50'
                    }`}
                  >
                    <span className="flex items-center gap-2">
                      <input type="checkbox" checked={checked} onChange={() => toggleDest(d.id)} />
                      {d.name}
                    </span>
                    <span className="text-[11px] text-slate-500">{d.district}</span>
                  </label>
                );
              })}
            </div>
          </div>

          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Start Date</label>
              <div className="relative">
                <Calendar className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
                <input
                  type="date"
                  required
                  value={startDate}
                  onChange={(e) => setStartDate(e.target.value)}
                  className="w-full pl-9 pr-2 py-2 rounded-xl border border-slate-300 text-xs"
                />
              </div>
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Duration (Days)</label>
              <input
                type="number"
                min={1}
                max={30}
                required
                value={durationDays}
                onChange={(e) => setDurationDays(Number(e.target.value))}
                className="w-full px-3 py-2 rounded-xl border border-slate-300 text-sm"
              />
            </div>
          </div>

          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Travellers</label>
              <div className="relative">
                <Users className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
                <input
                  type="number"
                  min={1}
                  max={50}
                  required
                  value={travellersCount}
                  onChange={(e) => setTravellersCount(Number(e.target.value))}
                  className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-300 text-sm"
                />
              </div>
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Available Budget (₹)</label>
              <input
                type="number"
                min={0}
                value={availableBudgetInr}
                onChange={(e) => setAvailableBudgetInr(Number(e.target.value))}
                className="w-full px-3 py-2 rounded-xl border border-slate-300 text-sm"
              />
            </div>
          </div>

          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Travel Mode</label>
              <select
                value={travelMode}
                onChange={(e) => setTravelMode(e.target.value)}
                className="w-full px-3 py-2 rounded-xl border border-slate-300 text-sm bg-white"
              >
                <option value="train">Train</option>
                <option value="bus">Bus (MSRTC / Volvo)</option>
                <option value="car">Car / Road Trip</option>
                <option value="flight_transfer">Flight + Local Transfer</option>
              </select>
            </div>
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Preference Tier</label>
              <select
                value={preferenceTier}
                onChange={(e) => setPreferenceTier(e.target.value)}
                className="w-full px-3 py-2 rounded-xl border border-slate-300 text-sm bg-white"
              >
                <option value="budget">Budget</option>
                <option value="standard">Standard</option>
                <option value="premium">Premium</option>
              </select>
            </div>
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">
              Round-Trip Distance Override (km, optional)
            </label>
            <input
              type="number"
              min={0}
              value={distanceOverride}
              onChange={(e) => setDistanceOverride(e.target.value)}
              placeholder="Leave blank to use clearly labelled estimate"
              className="w-full px-3 py-2 rounded-xl border border-slate-300 text-xs"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1.5">Interests</label>
            <div className="flex flex-wrap gap-1.5">
              {INTEREST_OPTIONS.map((tag) => (
                <button
                  type="button"
                  key={tag}
                  onClick={() => toggleInterest(tag)}
                  className={`px-2.5 py-1 rounded-full text-xs font-medium border ${
                    interests.includes(tag)
                      ? 'bg-saffron-600 text-white border-saffron-600'
                      : 'bg-slate-50 text-slate-600 border-slate-200'
                  }`}
                >
                  {tag}
                </button>
              ))}
            </div>
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Trip Notes (Optional)</label>
            <input
              type="text"
              value={notes}
              onChange={(e) => setNotes(e.target.value)}
              placeholder="e.g. Prefer early morning fort start"
              className="w-full px-3 py-2 rounded-xl border border-slate-300 text-xs"
            />
          </div>

          <div className="flex gap-2.5 pt-2">
            <button
              type="submit"
              disabled={busy}
              className="flex-1 inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl bg-slate-900 hover:bg-slate-800 text-white text-sm font-semibold disabled:opacity-60"
            >
              <Sparkles className="w-4 h-4" /> {busy ? 'Generating...' : 'Generate Plan'}
            </button>
            <button
              type="button"
              disabled={saving || selectedDestIds.length === 0}
              onClick={handleSaveTrip}
              className="flex-1 inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-xl bg-saffron-600 hover:bg-saffron-700 text-white text-sm font-semibold disabled:opacity-50"
            >
              <Save className="w-4 h-4" /> {saving ? 'Saving...' : 'Save Trip'}
            </button>
          </div>
        </form>

        {/* Right: Itinerary Preview & Budget Snapshot */}
        <div className="lg:col-span-7 space-y-6">
          {!previewItin ? (
            <div className="bg-white rounded-2xl p-10 border border-dashed border-slate-300 text-center text-slate-500">
              <Sparkles className="w-10 h-10 text-saffron-500 mx-auto mb-3" />
              <h3 className="font-bold text-slate-800">Ready to Build Your Maharashtra Itinerary</h3>
              <p className="text-xs mt-1 max-w-md mx-auto">
                Select one or more destinations on the left and click <strong>Generate Plan</strong> to preview your day-wise schedule and estimated budget, or click <strong>Save Trip</strong> directly.
              </p>
            </div>
          ) : (
            <>
              {previewBudget && (
                <div className="bg-white rounded-2xl p-5 border border-slate-200 space-y-4">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div>
                      <h2 className="font-bold text-slate-900">Trip Overview & Budget Breakdown</h2>
                      <p className="text-xs text-slate-500">
                        From {startingLocation} • {durationDays} day(s) • {travellersCount} traveller(s) •{' '}
                        {previewDistance ? `${previewDistance.km} km (${previewDistance.source.replace('_', ' ')})` : ''}
                      </p>
                    </div>
                    <div className="text-right">
                      <div className="text-xl font-extrabold text-saffron-700">
                        ₹{previewBudget.total_estimated_inr.toLocaleString('en-IN')}
                      </div>
                      <div className="text-xs text-slate-500">
                        ₹{previewBudget.per_person_inr.toLocaleString('en-IN')} / person
                      </div>
                      {availableBudgetInr > 0 && (
                        <div
                          className={`text-xs font-semibold mt-0.5 ${
                            previewBudget.remaining_budget_inr >= 0 ? 'text-emerald-700' : 'text-red-600'
                          }`}
                        >
                          Remaining vs ₹{availableBudgetInr.toLocaleString('en-IN')}:{' '}
                          {previewBudget.remaining_budget_inr >= 0
                            ? `+₹${previewBudget.remaining_budget_inr.toLocaleString('en-IN')}`
                            : `-₹${Math.abs(previewBudget.remaining_budget_inr).toLocaleString('en-IN')}`}
                        </div>
                      )}
                    </div>
                  </div>

                  {/* Category Breakdown Grid */}
                  <div className="grid grid-cols-2 sm:grid-cols-3 gap-2.5 text-xs">
                    <div className="p-2.5 rounded-xl bg-slate-50 border border-slate-200">
                      <div className="text-slate-500">Intercity Transport (Est.)</div>
                      <div className="font-bold text-slate-900 mt-0.5">
                        ₹{(previewBudget.breakdown_metadata?.transport_detail?.intercity_transport_inr ?? previewBudget.transportation_inr).toLocaleString('en-IN')}
                      </div>
                    </div>
                    <div className="p-2.5 rounded-xl bg-slate-50 border border-slate-200">
                      <div className="text-slate-500">Local Transport (Est.)</div>
                      <div className="font-bold text-slate-900 mt-0.5">
                        ₹{(previewBudget.breakdown_metadata?.transport_detail?.local_transport_inr ?? 0).toLocaleString('en-IN')}
                      </div>
                    </div>
                    <div className="p-2.5 rounded-xl bg-slate-50 border border-slate-200">
                      <div className="text-slate-500">Accommodation (Est.)</div>
                      <div className="font-bold text-slate-900 mt-0.5">
                        ₹{previewBudget.accommodation_inr.toLocaleString('en-IN')}
                      </div>
                    </div>
                    <div className="p-2.5 rounded-xl bg-slate-50 border border-slate-200">
                      <div className="text-slate-500">Food Budget (Est.)</div>
                      <div className="font-bold text-slate-900 mt-0.5">
                        ₹{previewBudget.food_inr.toLocaleString('en-IN')}
                      </div>
                    </div>
                    <div className="p-2.5 rounded-xl bg-slate-50 border border-slate-200">
                      <div className="text-slate-500">
                        Entry Tickets ({previewBudget.breakdown_metadata?.estimation_status?.entry_fees || 'verified'})
                      </div>
                      <div className="font-bold text-slate-900 mt-0.5">
                        ₹{previewBudget.entry_fees_inr.toLocaleString('en-IN')}
                      </div>
                    </div>
                    <div className="p-2.5 rounded-xl bg-slate-50 border border-slate-200">
                      <div className="text-slate-500">Activities & Misc (Est.)</div>
                      <div className="font-bold text-slate-900 mt-0.5">
                        ₹{(previewBudget.activities_inr + previewBudget.miscellaneous_inr).toLocaleString('en-IN')}
                      </div>
                    </div>
                  </div>

                  {/* Pocket-Friendly Budget Alert & Alternatives */}
                  {previewBudget.breakdown_metadata?.pocket_friendly_analysis && (
                    <div className="space-y-3">
                      {!previewBudget.breakdown_metadata.pocket_friendly_analysis.is_within_budget && (
                        <div className="rounded-xl bg-red-50 border border-red-200 p-3.5 text-xs text-red-900 space-y-1">
                          <div className="font-bold">Budget Insufficient — Explanation</div>
                          <p>{previewBudget.breakdown_metadata.pocket_friendly_analysis.insufficiency_reason}</p>
                        </div>
                      )}

                      {previewBudget.breakdown_metadata.pocket_friendly_analysis.affordable_alternatives.length > 0 && (
                        <div className="rounded-xl bg-emerald-50 border border-emerald-200 p-3.5 text-xs space-y-2">
                          <div className="font-bold text-emerald-900">Affordable Alternatives</div>
                          <div className="space-y-1.5">
                            {previewBudget.breakdown_metadata.pocket_friendly_analysis.affordable_alternatives.map((alt, i) => (
                              <div key={i} className="flex flex-wrap items-center justify-between gap-2 bg-white/80 rounded-lg p-2 border border-emerald-100">
                                <div>
                                  <span className="font-bold text-slate-900">{alt.title}</span>
                                  <span className="text-slate-600 ml-1.5">— {alt.description}</span>
                                </div>
                                <div className="font-bold text-emerald-700 shrink-0">
                                  ₹{alt.estimated_total_inr.toLocaleString('en-IN')} (Saves ₹{alt.savings_inr.toLocaleString('en-IN')})
                                </div>
                              </div>
                            ))}
                          </div>
                        </div>
                      )}

                      <div className="rounded-xl bg-slate-50 border border-slate-200 p-3.5 text-xs space-y-1">
                        <div className="font-bold text-slate-900">Cost-Saving & Logistics Recommendations</div>
                        <ul className="list-disc list-inside space-y-1 text-slate-600">
                          {previewBudget.breakdown_metadata.pocket_friendly_analysis.recommendations.map((rec, i) => (
                            <li key={i}>{rec}</li>
                          ))}
                        </ul>
                      </div>
                    </div>
                  )}

                  {previewBudget.breakdown_metadata?.entry_fee_verification?.unverified_sites?.length ? (
                    <div className="rounded-xl bg-amber-50 border border-amber-200 p-3 text-xs text-amber-900">
                      {previewBudget.breakdown_metadata.entry_fee_verification.warning}
                    </div>
                  ) : null}
                </div>
              )}

              <div className="bg-white rounded-2xl p-5 border border-slate-200 space-y-4">
                <div className="flex items-center justify-between">
                  <h2 className="font-bold text-slate-900">Day-Wise Itinerary (Editable)</h2>
                  <button
                    type="button"
                    onClick={handleGeneratePreview}
                    className="inline-flex items-center gap-1 text-xs font-semibold text-saffron-700 hover:underline"
                  >
                    <RefreshCw className="w-3.5 h-3.5" /> Regenerate
                  </button>
                </div>

                <div className="space-y-3">
                  {previewItin.map((item, idx) => (
                    <div key={idx} className="rounded-xl border border-slate-200 p-3.5 bg-slate-50 space-y-1.5">
                      <div className="flex items-center justify-between gap-2">
                        <div className="flex items-center gap-2 text-xs">
                          <span className="px-2 py-0.5 rounded bg-slate-900 text-white font-semibold">
                            Day {item.day_number}
                          </span>
                          <span className="px-2 py-0.5 rounded bg-white border border-slate-200 text-slate-700 font-medium">
                            {item.time_slot} • {item.duration_hours} hrs
                          </span>
                        </div>
                        <button
                          type="button"
                          onClick={() => removeItinItem(idx)}
                          className="text-slate-400 hover:text-red-600 p-1"
                          title="Remove item"
                        >
                          <Trash2 className="w-4 h-4" />
                        </button>
                      </div>
                      <input
                        type="text"
                        value={item.title}
                        onChange={(e) => updateItinItemTitle(idx, e.target.value)}
                        className="w-full bg-white px-2.5 py-1.5 rounded-lg border border-slate-200 text-sm font-semibold text-slate-900"
                      />
                      {item.notes && <p className="text-xs text-slate-600">{item.notes}</p>}
                    </div>
                  ))}
                </div>

                <button
                  type="button"
                  onClick={() =>
                    setPreviewItin([
                      ...previewItin,
                      {
                        day_number: durationDays,
                        order_index: previewItin.length + 1,
                        destination_id: selectedDestIds[0],
                        title: 'Custom Activity',
                        activity_type: 'leisure',
                        time_slot: 'Evening',
                        duration_hours: 1.5,
                        notes: 'Added custom itinerary stop.',
                      },
                    ])
                  }
                  className="inline-flex items-center gap-1.5 text-xs font-semibold text-slate-700 hover:text-slate-900"
                >
                  <Plus className="w-4 h-4" /> Add Custom Stop
                </button>
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
};
