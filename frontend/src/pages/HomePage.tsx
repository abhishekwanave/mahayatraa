import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  Compass,
  Map,
  Wallet,
  Users,
  FileText,
  CheckSquare,
  Calendar,
  Image as ImageIcon,
  Sun,
  Search,
  Sparkles,
  ArrowRight,
} from 'lucide-react';
import { api } from '../api/client';
import type { KnowledgeSearchResult, Trip } from '../types';

export const HomePage: React.FC = () => {
  const [query, setQuery] = useState('');
  const [searching, setSearching] = useState(false);
  const [ragResults, setRagResults] = useState<KnowledgeSearchResult[]>([]);
  const [ragMode, setRagMode] = useState<string>('');
  const [trips, setTrips] = useState<Trip[]>([]);

  useEffect(() => {
    api.getTrips().then(setTrips).catch(() => {});
  }, []);

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (query.trim().length < 2) return;
    setSearching(true);
    try {
      const res = await api.searchKnowledge(query.trim(), 5);
      setRagResults(res.results);
      setRagMode(res.mode);
    } finally {
      setSearching(false);
    }
  };

  const modules = [
    { to: '/explore', title: 'Destination Explorer', desc: 'Browse all 75 verified Maharashtra destinations by category, district & region.', icon: Compass, color: 'bg-orange-50 text-orange-700' },
    { to: '/planner', title: 'Smart Trip Planner', desc: 'Plan day-wise itineraries from any city, town, or village in India.', icon: Map, color: 'bg-emerald-50 text-emerald-700' },
    { to: '/budget', title: 'Budget Calculator', desc: '6-category cost breakdown distinguishing verified fees from estimates.', icon: Wallet, color: 'bg-blue-50 text-blue-700' },
    { to: '/expenses', title: 'Group Expense Splitter', desc: 'Equal & custom splitting, net balances, and simplified settlements.', icon: Users, color: 'bg-violet-50 text-violet-700' },
    { to: '/trips', title: 'My Trips', desc: 'Manage upcoming & completed trips, edit, duplicate, or review history.', icon: Calendar, color: 'bg-amber-50 text-amber-700' },
    { to: '/checklists', title: 'Travel Checklists', desc: 'Category-aware packing templates and custom checklist tracking.', icon: CheckSquare, color: 'bg-teal-50 text-teal-700' },
    { to: '/calendar', title: 'Travel Calendar', desc: 'Visual trip schedule with overlap detection across saved trips.', icon: Calendar, color: 'bg-indigo-50 text-indigo-700' },
    { to: '/gallery', title: 'Destination Gallery', desc: 'Attributed Wikimedia Commons photos & clean SVG fallbacks.', icon: ImageIcon, color: 'bg-rose-50 text-rose-700' },
    { to: '/best-time', title: 'Best Time to Visit', desc: 'Month-wise seasonal guidance and regional festival highlights.', icon: Sun, color: 'bg-yellow-50 text-yellow-700' },
    { to: '/reports', title: 'PDF Travel Reports', desc: 'Download complete A4 trip dossiers with itinerary, budget & sources.', icon: FileText, color: 'bg-slate-100 text-slate-700' },
  ];

  return (
    <div className="space-y-8">
      {/* Hero + Smart Knowledge Search */}
      <section className="rounded-3xl bg-gradient-to-br from-slate-900 via-slate-800 to-saffron-900 text-white p-6 sm:p-10 shadow-lg">
        <div className="max-w-3xl">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white/10 text-saffron-100 text-xs font-medium mb-4">
            <Sparkles className="w-3.5 h-3.5" />
            75 Unique Maharashtra Destinations • Verified Official Sources
          </div>
          <h1 className="text-3xl sm:text-4xl font-extrabold tracking-tight">
            Discover Maharashtra. Plan Smarter Trips.
          </h1>
          <p className="mt-3 text-slate-200 text-sm sm:text-base leading-relaxed">
            Explore Sahyadri forts, UNESCO rock-cut caves, Konkan beaches, tiger reserves, and hill stations.
            Build conflict-free itineraries, calculate transparent budgets, split group expenses, and export PDF dossiers.
          </p>

          <form onSubmit={handleSearch} className="mt-6 flex flex-col sm:flex-row gap-2.5">
            <div className="relative flex-1">
              <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-3.5" />
              <input
                type="text"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Ask knowledge base: e.g. 'UNESCO Buddhist murals', 'tiger safari Vidarbha', 'sea fort Malvan'..."
                className="w-full pl-10 pr-4 py-2.5 rounded-xl bg-white text-slate-900 text-sm placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-saffron-500"
              />
            </div>
            <button
              type="submit"
              disabled={searching}
              className="px-5 py-2.5 rounded-xl bg-saffron-600 hover:bg-saffron-500 text-white font-semibold text-sm transition-colors disabled:opacity-60"
            >
              {searching ? 'Searching...' : 'Smart Search'}
            </button>
          </form>

          {ragResults.length > 0 && (
            <div className="mt-5 bg-white/10 backdrop-blur rounded-2xl p-4 border border-white/15 space-y-2.5">
              <div className="flex items-center justify-between text-xs text-slate-300">
                <span>Top Knowledge Matches</span>
                <span className="px-2 py-0.5 rounded bg-white/10">Engine: {ragMode}</span>
              </div>
              {ragResults.map((r) => (
                <Link
                  key={r.id}
                  to={`/explore/${r.destination_id}`}
                  className="block rounded-xl bg-white/95 text-slate-900 p-3 hover:bg-white transition-colors"
                >
                  <div className="flex items-center justify-between">
                    <span className="font-semibold text-sm">{r.title}</span>
                    <span className="text-xs text-saffron-700 font-medium">Match {(r.score * 100).toFixed(0)}% →</span>
                  </div>
                  <p className="text-xs text-slate-600 mt-1 line-clamp-2">{r.snippet}</p>
                </Link>
              ))}
            </div>
          )}
        </div>
      </section>

      {/* Quick Stats */}
      <section className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div className="bg-white rounded-2xl p-4 border border-slate-200">
          <div className="text-2xl font-bold text-slate-900">75</div>
          <div className="text-xs text-slate-500 mt-0.5">Curated Destinations</div>
        </div>
        <div className="bg-white rounded-2xl p-4 border border-slate-200">
          <div className="text-2xl font-bold text-slate-900">9</div>
          <div className="text-xs text-slate-500 mt-0.5">Tourism Categories</div>
        </div>
        <div className="bg-white rounded-2xl p-4 border border-slate-200">
          <div className="text-2xl font-bold text-saffron-600">{trips.length}</div>
          <div className="text-xs text-slate-500 mt-0.5">Saved Trips in SQLite</div>
        </div>
        <div className="bg-white rounded-2xl p-4 border border-slate-200">
          <div className="text-2xl font-bold text-sahyadri-700">14</div>
          <div className="text-xs text-slate-500 mt-0.5">Official Govt/UNESCO Sources</div>
        </div>
      </section>

      {/* All Modules Grid */}
      <section>
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-xl font-bold text-slate-900">Platform Modules</h2>
          <Link to="/planner" className="text-sm font-semibold text-saffron-700 hover:underline flex items-center gap-1">
            Start Planning <ArrowRight className="w-4 h-4" />
          </Link>
        </div>
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {modules.map(({ to, title, desc, icon: Icon, color }) => (
            <Link
              key={to}
              to={to}
              className="group bg-white rounded-2xl p-5 border border-slate-200 hover:border-saffron-300 hover:shadow-md transition-all flex items-start gap-4"
            >
              <div className={`w-11 h-11 rounded-xl flex items-center justify-center shrink-0 ${color}`}>
                <Icon className="w-5 h-5" />
              </div>
              <div>
                <h3 className="font-bold text-slate-900 group-hover:text-saffron-700 transition-colors">{title}</h3>
                <p className="text-xs text-slate-600 mt-1 leading-relaxed">{desc}</p>
              </div>
            </Link>
          ))}
        </div>
      </section>
    </div>
  );
};
