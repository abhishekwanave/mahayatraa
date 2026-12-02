import React, { useEffect, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { CheckSquare, Plus, Trash2 } from 'lucide-react';
import { api } from '../api/client';
import type { ChecklistItem, ChecklistTemplate, Trip } from '../types';
import { EmptyState, LoadingState } from '../components/StatusWidgets';

export const ChecklistsPage: React.FC = () => {
  const [searchParams] = useSearchParams();
  const [trips, setTrips] = useState<Trip[]>([]);
  const [selectedTripId, setSelectedTripId] = useState('');
  const [templates, setTemplates] = useState<ChecklistTemplate[]>([]);
  const [items, setItems] = useState<ChecklistItem[]>([]);
  const [customTitle, setCustomTitle] = useState('');
  const [customCategory, setCustomCategory] = useState('Personal');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    Promise.all([api.getTrips(), api.getChecklistTemplates()])
      .then(([tList, tplRes]) => {
        setTrips(tList);
        setTemplates(tplRes.templates);
        const p = searchParams.get('trip');
        if (p && tList.some((t) => t.id === p)) setSelectedTripId(p);
        else if (tList.length > 0) setSelectedTripId(tList[0].id);
      })
      .finally(() => setLoading(false));
  }, [searchParams]);

  const loadChecklist = async (tripId: string) => {
    if (!tripId) return;
    const data = await api.getTripChecklist(tripId);
    setItems(data);
  };

  useEffect(() => {
    if (selectedTripId) loadChecklist(selectedTripId);
  }, [selectedTripId]);

  const handleToggle = async (item: ChecklistItem) => {
    const updated = await api.toggleChecklistItem(item.id, !item.is_completed);
    setItems((prev) => prev.map((x) => (x.id === updated.id ? updated : x)));
  };

  const handleAddCustom = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!customTitle.trim() || !selectedTripId) return;
    await api.addChecklistItem(selectedTripId, { category: customCategory, title: customTitle.trim() });
    setCustomTitle('');
    await loadChecklist(selectedTripId);
  };

  const handleAttachTemplate = async (templateId: string) => {
    const updated = await api.attachChecklistTemplate(selectedTripId, templateId);
    setItems(updated);
  };

  if (loading) return <LoadingState message="Loading travel checklists..." />;
  if (trips.length === 0) {
    return (
      <EmptyState
        title="No Saved Trips Found"
        description="Save a trip first to automatically generate its tailored packing checklist."
        action={
          <Link to="/planner" className="px-4 py-2 rounded-xl bg-saffron-600 text-white text-sm font-semibold">
            Open Smart Planner
          </Link>
        }
      />
    );
  }

  const completedCount = items.filter((i) => i.is_completed).length;

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Travel Checklist</h1>
          <p className="text-sm text-slate-600 mt-1">
            Predefined Maharashtra packing templates + custom checklist items persisted in SQLite.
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

      <div className="grid lg:grid-cols-12 gap-6">
        <div className="lg:col-span-4 space-y-6">
          <div className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
            <h2 className="font-bold text-sm text-slate-900">Progress</h2>
            <div className="text-2xl font-extrabold text-saffron-700">
              {completedCount} / {items.length} Completed
            </div>
            <div className="w-full h-2.5 bg-slate-100 rounded-full overflow-hidden">
              <div
                className="h-full bg-saffron-600 transition-all"
                style={{ width: `${items.length ? Math.round((completedCount / items.length) * 100) : 0}%` }}
              />
            </div>
          </div>

          <form onSubmit={handleAddCustom} className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
            <h2 className="font-bold text-sm text-slate-900 flex items-center gap-1.5">
              <Plus className="w-4 h-4 text-saffron-600" /> Add Custom Item
            </h2>
            <input
              type="text"
              required
              value={customTitle}
              onChange={(e) => setCustomTitle(e.target.value)}
              placeholder="e.g. Carry extra camera battery"
              className="w-full px-3 py-2 rounded-xl border border-slate-300 text-sm"
            />
            <select
              value={customCategory}
              onChange={(e) => setCustomCategory(e.target.value)}
              className="w-full px-3 py-2 rounded-xl border border-slate-300 text-sm bg-white"
            >
              <option value="Documents & Money">Documents & Money</option>
              <option value="Clothing & Footwear">Clothing & Footwear</option>
              <option value="Health & Safety">Health & Safety</option>
              <option value="Electronics & Navigation">Electronics & Navigation</option>
              <option value="Destination-Specific Gear">Destination-Specific Gear</option>
              <option value="Personal">Personal</option>
            </select>
            <button type="submit" className="w-full py-2 rounded-xl bg-saffron-600 text-white text-sm font-semibold">
              Add Item
            </button>
          </form>

          <div className="bg-white rounded-2xl p-5 border border-slate-200 space-y-2.5">
            <h2 className="font-bold text-sm text-slate-900">Attach Additional Templates</h2>
            {templates.map((tpl) => (
              <button
                key={tpl.id}
                onClick={() => handleAttachTemplate(tpl.id)}
                className="w-full text-left p-2.5 rounded-xl border border-slate-200 hover:border-saffron-300 hover:bg-saffron-50 text-xs transition-colors"
              >
                <div className="font-bold text-slate-900">+ {tpl.name}</div>
                <div className="text-slate-500 mt-0.5">{tpl.description}</div>
              </button>
            ))}
          </div>
        </div>

        <div className="lg:col-span-8 bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
          <h2 className="font-bold text-slate-900 flex items-center gap-2">
            <CheckSquare className="w-4 h-4 text-saffron-600" /> Trip Checklist Items
          </h2>
          {items.length === 0 ? (
            <p className="text-xs text-slate-500">No items yet. Attach a template or add a custom item.</p>
          ) : (
            <div className="divide-y divide-slate-100">
              {items.map((item) => (
                <div key={item.id} className="py-3 flex items-center justify-between gap-3">
                  <label className="flex items-start gap-3 cursor-pointer flex-1">
                    <input
                      type="checkbox"
                      checked={item.is_completed}
                      onChange={() => handleToggle(item)}
                      className="mt-1 w-4 h-4 accent-saffron-600"
                    />
                    <div>
                      <div className={`text-sm font-medium ${item.is_completed ? 'line-through text-slate-400' : 'text-slate-900'}`}>
                        {item.title}
                      </div>
                      <span className="text-[11px] text-slate-500">
                        {item.category} {item.is_custom ? '• Custom' : ''}
                      </span>
                    </div>
                  </label>
                  <button
                    onClick={async () => {
                      await api.deleteChecklistItem(item.id);
                      setItems((prev) => prev.filter((x) => x.id !== item.id));
                    }}
                    className="text-slate-400 hover:text-red-600 p-1"
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
