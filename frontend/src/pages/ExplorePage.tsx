import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Search, MapPin, Calendar, Ticket, Filter } from 'lucide-react';
import { api } from '../api/client';
import type { Category, DestinationSummary } from '../types';
import { EmptyState, ErrorAlert, LoadingState } from '../components/StatusWidgets';
import { DestinationImageView } from '../components/DestinationImageView';

export const ExplorePage: React.FC = () => {
  const [destinations, setDestinations] = useState<DestinationSummary[]>([]);
  const [categories, setCategories] = useState<Category[]>([]);
  const [regions, setRegions] = useState<string[]>([]);
  const [districts, setDistricts] = useState<string[]>([]);

  const [q, setQ] = useState('');
  const [categoryId, setCategoryId] = useState('');
  const [region, setRegion] = useState('');
  const [district, setDistrict] = useState('');

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    Promise.all([api.getCategories(), api.getFilterOptions()])
      .then(([cats, filters]) => {
        setCategories(cats);
        setRegions(filters.regions);
        setDistricts(filters.districts);
      })
      .catch(() => {});
  }, []);

  const fetchDestinations = async () => {
    setLoading(true);
    setError('');
    try {
      const data = await api.getDestinations({ q, category_id: categoryId, region, district });
      setDestinations(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load destinations');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    const timer = setTimeout(fetchDestinations, 200);
    return () => clearTimeout(timer);
  }, [q, categoryId, region, district]);

  const resetFilters = () => {
    setQ('');
    setCategoryId('');
    setRegion('');
    setDistrict('');
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Destination Explorer</h1>
          <p className="text-sm text-slate-600 mt-1">
            Explore all 75 unique Maharashtra destinations across 9 curated categories.
          </p>
        </div>
        <div className="text-sm font-semibold text-saffron-700 bg-saffron-50 px-3 py-1.5 rounded-lg border border-saffron-100">
          Showing {destinations.length} destination{destinations.length === 1 ? '' : 's'}
        </div>
      </div>

      {/* Search & Filters */}
      <div className="bg-white rounded-2xl p-4 border border-slate-200 shadow-sm space-y-3">
        <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <div className="relative">
            <Search className="w-4 h-4 text-slate-400 absolute left-3 top-3" />
            <input
              type="text"
              value={q}
              onChange={(e) => setQ(e.target.value)}
              placeholder="Search name, district, tag..."
              className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-300 text-sm focus:outline-none focus:ring-2 focus:ring-saffron-500"
            />
          </div>

          <select
            value={categoryId}
            onChange={(e) => setCategoryId(e.target.value)}
            className="w-full px-3 py-2 rounded-xl border border-slate-300 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-saffron-500"
          >
            <option value="">All Categories (9)</option>
            {categories.map((c) => (
              <option key={c.id} value={c.id}>
                {c.name}
              </option>
            ))}
          </select>

          <select
            value={region}
            onChange={(e) => setRegion(e.target.value)}
            className="w-full px-3 py-2 rounded-xl border border-slate-300 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-saffron-500"
          >
            <option value="">All Regions</option>
            {regions.map((r) => (
              <option key={r} value={r}>
                {r}
              </option>
            ))}
          </select>

          <select
            value={district}
            onChange={(e) => setDistrict(e.target.value)}
            className="w-full px-3 py-2 rounded-xl border border-slate-300 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-saffron-500"
          >
            <option value="">All Districts</option>
            {districts.map((d) => (
              <option key={d} value={d}>
                {d}
              </option>
            ))}
          </select>
        </div>

        {(q || categoryId || region || district) && (
          <div className="flex items-center justify-between pt-1 text-xs">
            <span className="text-slate-500 flex items-center gap-1">
              <Filter className="w-3.5 h-3.5" /> Active filters applied
            </span>
            <button onClick={resetFilters} className="text-saffron-700 font-semibold hover:underline">
              Clear all filters
            </button>
          </div>
        )}
      </div>

      {error && <ErrorAlert message={error} onRetry={fetchDestinations} />}

      {loading ? (
        <LoadingState message="Loading Maharashtra destinations..." />
      ) : destinations.length === 0 ? (
        <EmptyState
          title="No destinations matched your filters"
          description="Try clearing your search query or selecting a different category or region."
          action={
            <button
              onClick={resetFilters}
              className="px-4 py-2 rounded-xl bg-saffron-600 text-white text-sm font-semibold"
            >
              Reset Filters
            </button>
          }
        />
      ) : (
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-5">
          {destinations.map((d) => {
            const feeVerified = d.entry_fee?.verification_status === 'verified';
            return (
              <Link
                key={d.id}
                to={`/explore/${d.id}`}
                className="group bg-white rounded-2xl border border-slate-200 overflow-hidden hover:shadow-md hover:border-saffron-300 transition-all flex flex-col"
              >
                <div className="h-44 bg-slate-100 relative overflow-hidden">
                  <DestinationImageView
                    src={d.primary_image?.image_url}
                    alt={d.primary_image?.title || d.name}
                    destinationId={d.id}
                    categoryId={d.category_id}
                    className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                  />
                  <span className="absolute top-3 left-3 px-2.5 py-1 rounded-full bg-white/95 text-slate-800 text-[11px] font-semibold shadow-sm">
                    {d.category_name}
                  </span>
                </div>

                <div className="p-4 flex-1 flex flex-col justify-between space-y-3">
                  <div>
                    <h3 className="font-bold text-slate-900 group-hover:text-saffron-700 transition-colors">
                      {d.name}
                    </h3>
                    <p className="text-xs text-slate-500 flex items-center gap-1 mt-0.5">
                      <MapPin className="w-3.5 h-3.5" /> {d.district}, {d.region}
                    </p>
                    <p className="text-xs text-slate-600 mt-2 line-clamp-2 leading-relaxed">{d.tagline}</p>
                  </div>

                  <div className="pt-2 border-t border-slate-100 flex items-center justify-between text-[11px]">
                    <span className="text-slate-500 flex items-center gap-1">
                      <Calendar className="w-3.5 h-3.5" /> {d.peak_season}
                    </span>
                    <span
                      className={`inline-flex items-center gap-1 px-2 py-0.5 rounded font-medium ${
                        feeVerified ? 'bg-emerald-50 text-emerald-700' : 'bg-amber-50 text-amber-800'
                      }`}
                    >
                      <Ticket className="w-3 h-3" />
                      {feeVerified ? `₹${d.entry_fee.indian_adult_inr}` : 'Check Portal'}
                    </span>
                  </div>
                </div>
              </Link>
            );
          })}
        </div>
      )}
    </div>
  );
};
