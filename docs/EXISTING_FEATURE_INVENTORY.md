# Existing Feature Inventory

All 11 existing user-facing modules in `MahaYatra_Original_Backup` were verified in source code and tests:

| # | Feature | Frontend Page(s) | Backend Router(s) & Service(s) | Status |
|---|---|---|---|---|
| 1 | **Home & Smart Knowledge Search** | `HomePage.tsx` (`/`) | `knowledge.py`, `rag_service.py` | Working (semantic search returns snippets; no LLM answer generation yet) |
| 2 | **Destination Explorer** | `ExplorePage.tsx` (`/explore`) | `destinations.py` | Working (75 destinations, search, category/region/district/month filters) |
| 3 | **Explore the Place (Detail)** | `DestinationDetailPage.tsx` (`/explore/:id`) | `destinations.py` | Working (overview, history, attractions, tips, restrictions, verified vs unverified fees, official sources) |
| 4 | **Smart Trip Planner** | `PlannerPage.tsx` (`/planner`) | `trips.py`, `trip_planner.py`, `budget_calculator.py` | Working (rule-based itinerary + 6-category budget preview & save) |
| 5 | **My Trips / Saved Plans** | `TripsPage.tsx` (`/trips`) | `trips.py` | Working (list, view, update, regenerate, duplicate, delete) |
| 6 | **Budget Calculator** | `BudgetPage.tsx` (`/budget`) | `trips.py`, `budget_calculator.py` | Working (6 categories, per-person, pocket-friendly alternatives, verified vs unverified fees) |
| 7 | **Group Expense Splitter** | `ExpensesPage.tsx` (`/expenses`) | `expenses.py`, `expense_splitter.py` | Working (members, equal/custom splits, net balances, greedy settlement suggestions, recorded settlements) |
| 8 | **Travel Checklists** | `ChecklistsPage.tsx` (`/checklists`) | `checklists.py`, `checklist_service.py` | Working (category templates + custom items persisted in DB) |
| 9 | **Travel Calendar** | `CalendarPage.tsx` (`/calendar`) | `calendar.py` | Working (upcoming/active/past events + date overlap detection) |
| 10 | **Destination Gallery** | `GalleryPage.tsx` (`/gallery`) | `gallery.py` | Working (24 local verified photos + 51 deterministic SVG fallbacks + 9 category fallbacks) |
| 11 | **Best Time to Visit** | `BestTimePage.tsx` (`/best-time`) | `destinations.py` | Working (month-wise seasonal filtering) |
| 12 | **PDF Travel Reports** | `ReportsPage.tsx` (`/reports`) | `reports.py`, `pdf_generator.py` | Working (ReportLab A4 PDF with summary, itinerary, destinations, budget vs actuals, group balances, sources) |
