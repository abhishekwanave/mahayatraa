import React from 'react';
import { NavLink, Link } from 'react-router-dom';
import {
  Compass,
  Map,
  Wallet,
  Briefcase,
  Users,
  FileText,
  CheckSquare,
  Calendar,
  Image as ImageIcon,
  Sun,
  Menu,
  X,
} from 'lucide-react';

const NAV_ITEMS = [
  { to: '/explore', label: 'Explore Places', icon: Compass },
  { to: '/planner', label: 'Smart Planner', icon: Map },
  { to: '/trips', label: 'My Trips', icon: Briefcase },
  { to: '/budget', label: 'Budget', icon: Wallet },
  { to: '/expenses', label: 'Group Expenses', icon: Users },
  { to: '/checklists', label: 'Checklists', icon: CheckSquare },
  { to: '/calendar', label: 'Calendar', icon: Calendar },
  { to: '/gallery', label: 'Gallery', icon: ImageIcon },
  { to: '/best-time', label: 'Best Time', icon: Sun },
  { to: '/reports', label: 'PDF Reports', icon: FileText },
];

export const Layout: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [mobileOpen, setMobileOpen] = React.useState(false);

  return (
    <div className="min-h-screen flex flex-col bg-slate-50 text-slate-900">
      <header className="sticky top-0 z-40 bg-white border-b border-slate-200 shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-4">
          <Link to="/" className="flex items-center gap-2.5 shrink-0">
            <div className="w-9 h-9 rounded-lg bg-gradient-to-br from-saffron-600 to-saffron-700 text-white flex items-center justify-center font-bold text-lg shadow-sm">
              M
            </div>
            <div>
              <span className="font-bold text-lg tracking-tight text-slate-900">MahaYatra</span>
              <span className="hidden sm:block text-[11px] text-slate-500 -mt-1">
                Maharashtra Smart Tourism
              </span>
            </div>
          </Link>

          <nav className="hidden lg:flex items-center gap-1 overflow-x-auto">
            {NAV_ITEMS.map(({ to, label, icon: Icon }) => (
              <NavLink
                key={to}
                to={to}
                className={({ isActive }) =>
                  `flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg text-xs font-medium whitespace-nowrap transition-colors ${
                    isActive
                      ? 'bg-saffron-50 text-saffron-700 border border-saffron-100'
                      : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
                  }`
                }
              >
                <Icon className="w-3.5 h-3.5" />
                {label}
              </NavLink>
            ))}
          </nav>

          <button
            type="button"
            onClick={() => setMobileOpen(!mobileOpen)}
            className="lg:hidden p-2 rounded-lg text-slate-600 hover:bg-slate-100"
            aria-label="Toggle navigation"
          >
            {mobileOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
          </button>
        </div>

        {mobileOpen && (
          <nav className="lg:hidden border-t border-slate-200 bg-white px-4 py-3 grid grid-cols-2 gap-1.5">
            {NAV_ITEMS.map(({ to, label, icon: Icon }) => (
              <NavLink
                key={to}
                to={to}
                onClick={() => setMobileOpen(false)}
                className={({ isActive }) =>
                  `flex items-center gap-2 px-3 py-2 rounded-lg text-xs font-medium ${
                    isActive
                      ? 'bg-saffron-50 text-saffron-700'
                      : 'text-slate-600 hover:bg-slate-100'
                  }`
                }
              >
                <Icon className="w-4 h-4" />
                {label}
              </NavLink>
            ))}
          </nav>
        )}
      </header>

      <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 py-6">{children}</main>

      <footer className="bg-white border-t border-slate-200 mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 py-5 flex flex-col sm:flex-row items-center justify-between gap-2 text-xs text-slate-500">
          <p>MahaYatra — Maharashtra Tourism Discovery & Smart Trip Planning Platform (75 Verified Destinations)</p>
          <p>Entry fees & official links distinguish verified government sources from estimated planning rates.</p>
        </div>
      </footer>
    </div>
  );
};
