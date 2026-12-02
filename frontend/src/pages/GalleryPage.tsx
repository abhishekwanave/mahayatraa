import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { ExternalLink, Image as ImageIcon } from 'lucide-react';
import { api } from '../api/client';
import type { Category, GalleryItem } from '../types';
import { LoadingState } from '../components/StatusWidgets';
import { DestinationImageView } from '../components/DestinationImageView';

export const GalleryPage: React.FC = () => {
  const [items, setItems] = useState<GalleryItem[]>([]);
  const [categories, setCategories] = useState<Category[]>([]);
  const [categoryId, setCategoryId] = useState('');
  const [verifiedOnly, setVerifiedOnly] = useState(false);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.getCategories().then(setCategories).catch(() => {});
  }, []);

  useEffect(() => {
    setLoading(true);
    api
      .getGallery({ category_id: categoryId, verified_only: verifiedOnly })
      .then((res) => setItems(res.items))
      .finally(() => setLoading(false));
  }, [categoryId, verifiedOnly]);

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">Destination Gallery</h1>
          <p className="text-sm text-slate-600 mt-1">
            Licensed Wikimedia Commons photography with explicit attribution, plus clean local vector fallbacks.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-3">
          <select
            value={categoryId}
            onChange={(e) => setCategoryId(e.target.value)}
            className="px-3 py-2 rounded-xl border border-slate-300 bg-white text-sm"
          >
            <option value="">All Categories</option>
            {categories.map((c) => (
              <option key={c.id} value={c.id}>
                {c.name}
              </option>
            ))}
          </select>

          <label className="inline-flex items-center gap-2 text-xs font-semibold text-slate-700 bg-white px-3 py-2 rounded-xl border border-slate-300 cursor-pointer">
            <input
              type="checkbox"
              checked={verifiedOnly}
              onChange={(e) => setVerifiedOnly(e.target.checked)}
              className="accent-saffron-600"
            />
            Verified Photos Only
          </label>
        </div>
      </div>

      {loading ? (
        <LoadingState message="Loading destination gallery..." />
      ) : (
        <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-5">
          {items.map((item) => (
            <div key={item.id} className="bg-white rounded-2xl border border-slate-200 overflow-hidden flex flex-col">
              <div className="h-48 bg-slate-100 relative">
                <DestinationImageView
                  src={item.image_url}
                  alt={item.title}
                  destinationId={item.destination_id}
                  categoryId={item.category_id}
                />
                <span
                  className={`absolute top-3 right-3 px-2.5 py-0.5 rounded-full text-[11px] font-semibold ${
                    item.is_fallback ? 'bg-slate-900/80 text-white' : 'bg-emerald-600 text-white'
                  }`}
                >
                  {item.is_fallback ? 'Local Artwork' : item.license}
                </span>
              </div>
              <div className="p-4 flex-1 flex flex-col justify-between space-y-2 text-xs">
                <div>
                  <Link
                    to={`/explore/${item.destination_id}`}
                    className="font-bold text-sm text-slate-900 hover:text-saffron-700"
                  >
                    {item.destination_name}
                  </Link>
                  <p className="text-slate-500 mt-0.5">
                    {item.category_name} • {item.district}
                  </p>
                  <p className="text-slate-700 mt-1.5">{item.title}</p>
                </div>
                <div className="pt-2 border-t border-slate-100 flex items-center justify-between text-[11px] text-slate-500">
                  <span className="flex items-center gap-1">
                    <ImageIcon className="w-3 h-3" /> {item.attribution}
                  </span>
                  {!item.is_fallback && (
                    <a
                      href={item.source_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1 text-saffron-700 font-semibold hover:underline"
                    >
                      Source <ExternalLink className="w-3 h-3" />
                    </a>
                  )}
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
