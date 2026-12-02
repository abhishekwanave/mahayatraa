import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Sun, CloudRain, Snowflake, MapPin } from 'lucide-react';
import { api } from '../api/client';
import type { DestinationSummary } from '../types';
import { LoadingState } from '../components/StatusWidgets';

const MONTHS = [
  { num: 1, name: 'January', season: 'Winter' },
  { num: 2, name: 'February', season: 'Winter' },
  { num: 3, name: 'March', season: 'Summer' },
  { num: 4, name: 'April', season: 'Summer' },
  { num: 5, name: 'May', season: 'Summer' },
  { num: 6, name: 'June', season: 'Monsoon' },
  { num: 7, name: 'July', season: 'Monsoon' },
  { num: 8, name: 'August', season: 'Monsoon' },
  { num: 9, name: 'September', season: 'Monsoon' },
  { num: 10, name: 'October', season: 'Post-Monsoon' },
  { num: 11, name: 'November', season: 'Winter' },
  { num: 12, name: 'December', season: 'Winter' },
];

export const BestTimePage: React.FC = () => {
  const [selectedMonth, setSelectedMonth] = useState<number>(new Date().getMonth() + 1);
  const [destinations, setDestinations] = useState<DestinationSummary[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    api
      .getDestinations({ month: selectedMonth })
      .then(setDestinations)
      .finally(() => setLoading(false));
  }, [selectedMonth]);

  const activeMonthObj = MONTHS.find((m) => m.num === selectedMonth)!;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Best Time to Visit Maharashtra</h1>
        <p className="text-sm text-slate-600 mt-1">
          Month-wise seasonal guidance based on historical climate patterns (not a live weather forecast).
        </p>
      </div>

      {/* Seasonal Summary Cards */}
      <div className="grid md:grid-cols-3 gap-4">
        <div className="bg-white rounded-2xl p-4 border border-slate-200 flex items-start gap-3">
          <div className="w-10 h-10 rounded-xl bg-blue-50 text-blue-700 flex items-center justify-center shrink-0">
            <Snowflake className="w-5 h-5" />
          </div>
          <div className="text-xs">
            <div className="font-bold text-slate-900 text-sm">Winter (Nov – Feb)</div>
            <p className="text-slate-600 mt-1">Peak season across caves, forts, Vidarbha wildlife sanctuaries, and Konkan beaches.</p>
          </div>
        </div>
        <div className="bg-white rounded-2xl p-4 border border-slate-200 flex items-start gap-3">
          <div className="w-10 h-10 rounded-xl bg-emerald-50 text-emerald-700 flex items-center justify-center shrink-0">
            <CloudRain className="w-5 h-5" />
          </div>
          <div className="text-xs">
            <div className="font-bold text-slate-900 text-sm">Monsoon (Jun – Sep)</div>
            <p className="text-slate-600 mt-1">Best for Sahyadri waterfalls, Kaas Plateau blooms (Sep), and misty fort treks. Avoid rough sea ferries.</p>
          </div>
        </div>
        <div className="bg-white rounded-2xl p-4 border border-slate-200 flex items-start gap-3">
          <div className="w-10 h-10 rounded-xl bg-amber-50 text-amber-700 flex items-center justify-center shrink-0">
            <Sun className="w-5 h-5" />
          </div>
          <div className="text-xs">
            <div className="font-bold text-slate-900 text-sm">Summer (Mar – May)</div>
            <p className="text-slate-600 mt-1">Ideal for high-altitude hill stations (Mahabaleshwar, Matheran, Chikhaldara) and tiger sightings near waterholes.</p>
          </div>
        </div>
      </div>

      {/* Month Picker */}
      <div className="bg-white rounded-2xl p-4 border border-slate-200">
        <div className="grid grid-cols-3 sm:grid-cols-6 lg:grid-cols-12 gap-2">
          {MONTHS.map((m) => (
            <button
              key={m.num}
              onClick={() => setSelectedMonth(m.num)}
              className={`py-2 px-2 rounded-xl text-xs font-semibold border transition-all ${
                selectedMonth === m.num
                  ? 'bg-saffron-600 text-white border-saffron-600 shadow-sm'
                  : 'bg-slate-50 text-slate-700 border-slate-200 hover:bg-slate-100'
              }`}
            >
              {m.name.slice(0, 3)}
            </button>
          ))}
        </div>
      </div>

      <div className="flex items-center justify-between">
        <h2 className="text-lg font-bold text-slate-900">
          Recommended in {activeMonthObj.name} ({activeMonthObj.season})
        </h2>
        <span className="text-xs font-semibold text-saffron-700 bg-saffron-50 px-3 py-1 rounded-full">
          {destinations.length} destinations
        </span>
      </div>

      {loading ? (
        <LoadingState message={`Finding best places for ${activeMonthObj.name}...`} />
      ) : (
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {destinations.map((d) => (
            <Link
              key={d.id}
              to={`/explore/${d.id}`}
              className="bg-white rounded-2xl p-4 border border-slate-200 hover:border-saffron-300 hover:shadow-sm transition-all space-y-2"
            >
              <div className="flex items-center justify-between">
                <span className="text-[11px] font-semibold px-2 py-0.5 rounded bg-slate-100 text-slate-700">
                  {d.category_name}
                </span>
                <span className="text-[11px] font-medium text-sahyadri-700">{d.peak_season}</span>
              </div>
              <h3 className="font-bold text-slate-900">{d.name}</h3>
              <p className="text-xs text-slate-500 flex items-center gap-1">
                <MapPin className="w-3.5 h-3.5" /> {d.district}, {d.region}
              </p>
              <p className="text-xs text-slate-600 line-clamp-2">{d.tagline}</p>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
};
