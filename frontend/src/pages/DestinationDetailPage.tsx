import React, { useEffect, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import {
  ArrowLeft,
  MapPin,
  Clock,
  ExternalLink,
  ShieldCheck,
  AlertTriangle,
  Train,
  Plane,
  Info,
  Calendar,
  Plus,
} from 'lucide-react';
import { api } from '../api/client';
import type { DestinationDetail } from '../types';
import { ErrorAlert, LoadingState } from '../components/StatusWidgets';
import { DestinationImageView } from '../components/DestinationImageView';

export const DestinationDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [dest, setDest] = useState<DestinationDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    if (!id) return;
    setLoading(true);
    api
      .getDestinationDetail(id)
      .then(setDest)
      .catch((err) => setError(err instanceof Error ? err.message : 'Destination not found'))
      .finally(() => setLoading(false));
  }, [id]);

  if (loading) return <LoadingState message="Loading destination dossier..." />;
  if (error || !dest) return <ErrorAlert message={error || 'Destination not found'} />;

  const feeVerified = dest.entry_fee?.verification_status === 'verified';

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <Link to="/explore" className="inline-flex items-center gap-1.5 text-sm font-medium text-slate-600 hover:text-slate-900">
          <ArrowLeft className="w-4 h-4" /> Back to Explore Places
        </Link>
        <button
          onClick={() => navigate(`/planner?dest=${dest.id}`)}
          className="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-saffron-600 hover:bg-saffron-700 text-white text-sm font-semibold shadow-sm"
        >
          <Plus className="w-4 h-4" /> Plan a Trip Here
        </button>
      </div>

      {/* Hero Header */}
      <div className="bg-white rounded-3xl border border-slate-200 overflow-hidden shadow-sm">
        <div className="grid md:grid-cols-5">
          <div className="md:col-span-2 h-64 md:h-auto bg-slate-100 relative">
            <DestinationImageView
              src={dest.primary_image?.image_url}
              alt={dest.primary_image?.title || dest.name}
              destinationId={dest.id}
              categoryId={dest.category_id}
            />
          </div>
          <div className="md:col-span-3 p-6 sm:p-8 space-y-4">
            <div className="flex flex-wrap items-center gap-2">
              <span className="px-3 py-1 rounded-full bg-saffron-50 text-saffron-700 text-xs font-semibold border border-saffron-100">
                {dest.category_name}
              </span>
              <span className="px-3 py-1 rounded-full bg-slate-100 text-slate-700 text-xs font-medium flex items-center gap-1">
                <MapPin className="w-3.5 h-3.5" /> {dest.district}, {dest.region}
              </span>
            </div>
            <h1 className="text-2xl sm:text-3xl font-extrabold text-slate-900">{dest.name}</h1>
            <p className="text-slate-600 text-sm sm:text-base">{dest.tagline}</p>
            <p className="text-slate-700 text-sm leading-relaxed">{dest.overview}</p>

            {/* Entry Fee Verification Box */}
            <div
              className={`rounded-xl p-3.5 border text-xs ${
                feeVerified ? 'bg-emerald-50 border-emerald-200 text-emerald-900' : 'bg-amber-50 border-amber-200 text-amber-900'
              }`}
            >
              <div className="font-bold flex items-center gap-1.5">
                {feeVerified ? <ShieldCheck className="w-4 h-4 text-emerald-700" /> : <AlertTriangle className="w-4 h-4 text-amber-700" />}
                {feeVerified
                  ? `Verified Entry Fee: ₹${dest.entry_fee.indian_adult_inr} (Indian Adult)${
                      dest.entry_fee.foreign_adult_inr ? ` / ₹${dest.entry_fee.foreign_adult_inr} (Foreign)` : ''
                    }`
                  : 'Entry Fee Status: Unverified (Not Treated as Free)'}
              </div>
              {dest.entry_fee?.notes && <p className="mt-1 opacity-90">{dest.entry_fee.notes}</p>}
            </div>
          </div>
        </div>
      </div>

      {/* History & Culture + Attractions */}
      <div className="grid lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 space-y-6">
          <section className="bg-white rounded-2xl p-6 border border-slate-200 space-y-3">
            <h2 className="text-lg font-bold text-slate-900">History & Cultural Significance</h2>
            <p className="text-sm text-slate-700 leading-relaxed">{dest.history_summary}</p>
            <p className="text-sm text-slate-700 leading-relaxed">{dest.cultural_significance}</p>
          </section>

          <section className="bg-white rounded-2xl p-6 border border-slate-200 space-y-4">
            <h2 className="text-lg font-bold text-slate-900">Key Attractions & Visit Durations</h2>
            <div className="space-y-3">
              {dest.attractions.map((a) => (
                <div key={a.id} className="rounded-xl bg-slate-50 p-4 border border-slate-200">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <h3 className="font-bold text-slate-900 text-sm">{a.name}</h3>
                    <span className="inline-flex items-center gap-1 text-xs font-semibold text-saffron-700 bg-saffron-50 px-2.5 py-0.5 rounded-full">
                      <Clock className="w-3.5 h-3.5" /> {a.recommended_hours} hrs
                    </span>
                  </div>
                  <p className="text-xs text-slate-600 mt-1.5 leading-relaxed">{a.description}</p>
                </div>
              ))}
            </div>
          </section>

          {/* Official Websites & References */}
          <section className="bg-white rounded-2xl p-6 border border-slate-200 space-y-4">
            <h2 className="text-lg font-bold text-slate-900">Official Websites & Trusted References</h2>
            <div className="space-y-3">
              {dest.official_sources.map((src) => (
                <div key={src.id} className="rounded-xl border border-slate-200 p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                  <div className="space-y-1">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="font-bold text-sm text-slate-900">{src.website_title}</span>
                      <span className="px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-50 text-emerald-700 border border-emerald-200">
                        {src.verification_status}
                      </span>
                      <span className="px-2 py-0.5 rounded text-[10px] font-medium bg-slate-100 text-slate-700">
                        {src.source_type}
                      </span>
                    </div>
                    <p className="text-xs font-medium text-slate-700">{src.organisation_name}</p>
                    <p className="text-xs text-slate-500">{src.description}</p>
                    <p className="text-[11px] text-slate-400">Last checked: {src.last_checked}</p>
                  </div>
                  <a
                    href={src.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-slate-900 hover:bg-slate-800 text-white text-xs font-semibold shrink-0"
                  >
                    Visit Official Site <ExternalLink className="w-3.5 h-3.5" />
                  </a>
                </div>
              ))}
            </div>
          </section>
        </div>

        {/* Right Sidebar: Local Info, Seasonal Guidance, Tips, Facilities */}
        <div className="space-y-6">
          <section className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
            <h2 className="text-base font-bold text-slate-900 flex items-center gap-2">
              <Calendar className="w-4 h-4 text-saffron-600" /> Best Time & Seasonal Guidance
            </h2>
            <p className="text-xs font-semibold text-sahyadri-700">Peak Season: {dest.peak_season}</p>
            <div className="space-y-2 text-xs text-slate-600">
              {dest.seasonal_guidance?.summer && (
                <div><span className="font-semibold text-slate-800">Summer:</span> {dest.seasonal_guidance.summer}</div>
              )}
              {dest.seasonal_guidance?.monsoon && (
                <div><span className="font-semibold text-slate-800">Monsoon:</span> {dest.seasonal_guidance.monsoon}</div>
              )}
              {dest.seasonal_guidance?.winter && (
                <div><span className="font-semibold text-slate-800">Winter:</span> {dest.seasonal_guidance.winter}</div>
              )}
            </div>
            {dest.festivals.length > 0 && (
              <div className="pt-2 border-t border-slate-100 text-xs">
                <span className="font-semibold text-slate-800">Festivals:</span> {dest.festivals.join(', ')}
              </div>
            )}
          </section>

          <section className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
            <h2 className="text-base font-bold text-slate-900 flex items-center gap-2">
              <Info className="w-4 h-4 text-saffron-600" /> Local Transport & Info
            </h2>
            <div className="space-y-2 text-xs text-slate-600">
              <div className="flex items-start gap-2">
                <Train className="w-4 h-4 text-slate-400 shrink-0 mt-0.5" />
                <div><span className="font-semibold text-slate-800">Nearest Railhead:</span> {dest.local_info?.nearest_railhead || dest.nearest_hub}</div>
              </div>
              <div className="flex items-start gap-2">
                <Plane className="w-4 h-4 text-slate-400 shrink-0 mt-0.5" />
                <div><span className="font-semibold text-slate-800">Nearest Airport:</span> {dest.local_info?.nearest_airport || 'Check regional hub'}</div>
              </div>
              {dest.local_info?.local_transport && (
                <p><span className="font-semibold text-slate-800">Local Transport:</span> {dest.local_info.local_transport}</p>
              )}
              <p><span className="font-semibold text-slate-800">Nearest Hub:</span> {dest.nearest_hub} (~{dest.approx_hub_distance_km} km)</p>
            </div>
          </section>

          <section className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
            <h2 className="text-base font-bold text-slate-900">Facilities</h2>
            <div className="flex flex-wrap gap-1.5">
              {dest.facilities.map((f, i) => (
                <span key={i} className="px-2.5 py-1 rounded-lg bg-slate-100 text-slate-700 text-xs font-medium">
                  {f}
                </span>
              ))}
            </div>
          </section>

          <section className="bg-white rounded-2xl p-5 border border-slate-200 space-y-3">
            <h2 className="text-base font-bold text-slate-900">Travel Tips & Restrictions</h2>
            <ul className="list-disc list-inside space-y-1.5 text-xs text-slate-600">
              {dest.travel_tips.map((t, i) => (
                <li key={i}>{t}</li>
              ))}
            </ul>
            {dest.restrictions.length > 0 && (
              <div className="pt-2 border-t border-slate-100">
                <p className="text-xs font-semibold text-red-700 mb-1">Important Restrictions:</p>
                <ul className="list-disc list-inside space-y-1 text-xs text-red-700">
                  {dest.restrictions.map((r, i) => (
                    <li key={i}>{r}</li>
                  ))}
                </ul>
              </div>
            )}
          </section>
        </div>
      </div>
    </div>
  );
};
