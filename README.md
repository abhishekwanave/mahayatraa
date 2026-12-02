# MahaYatra — Maharashtra Tourism Discovery & Smart Trip Planning Platform

A full-stack tourism discovery, smart trip planning, budgeting, group expense splitting, and PDF travel dossier platform covering **75 unique Maharashtra destinations** across 9 categories.

## Technology Stack

- **Frontend**: React 18, TypeScript, Vite, Tailwind CSS, Lucide React, React Router DOM
- **Backend**: Python 3.13, FastAPI, SQLAlchemy 2.0, Pydantic v2, ReportLab
- **Database**: SQLite (`backend/mahayatra.db`)
- **Knowledge Retrieval**: ChromaDB + Sentence Transformers (`all-MiniLM-L6-v2`) with automatic TF-IDF cosine-similarity fallback offline

## Implemented Modules (11/11)

1. **Destination Explorer** (`/explore`) — Search & filter all 75 destinations by category, region, district, and month.
2. **Explore the Place** (`/explore/:id`) — Overview, history, attractions with durations, local transport, facilities, travel tips, restrictions, verified vs unverified entry fees, and Official Websites & References.
3. **Smart Trip Planner** (`/planner`) — Rule-based itinerary generator starting from any city, town, or village in India; supports editing, saving, and regenerating itineraries.
4. **Budget Calculator** (`/budget`) — 6-category breakdown (Transportation, Accommodation, Food, Entry Fees, Activities, Miscellaneous), per-person cost, and explicit separation of verified fees from estimates (missing entry fees are never treated as free).
5. **My Trips** (`/trips`) — Create, view, edit, duplicate, mark completed/upcoming, and delete trips with confirmation.
6. **Group Expense Splitter & Actual Tracker** (`/expenses`) — Manage members, record expenses (equal or custom split), view net balances, see simplified "who owes whom" settlements, record settlements, and compare actuals vs estimated budget.
7. **Travel Report Generator** (`/reports`) — Downloadable A4 ReportLab PDF dossiers containing actual saved trip data, itinerary, budget vs expenses, group balances, and official sources.
8. **Travel Checklist** (`/checklists`) — Category-aware packing templates + custom items persisted in SQLite.
9. **Travel Calendar** (`/calendar`) — Month navigation, upcoming/active/past trip classification, and date overlap detection.
10. **Destination Gallery** (`/gallery`) — Attributed Wikimedia Commons photography and clean category SVG fallbacks.
11. **Best Time to Visit** (`/best-time`) — Month-wise seasonal guidance and regional festival highlights.

## Local Setup & Run Commands (Windows PowerShell)

### 1. Backend Setup & Start
```powershell
cd C:\Users\ABHISHEK\Documents\MahaYatra\backend
.\.venv313\Scripts\python.exe scripts\validate_datasets.py
.\.venv313\Scripts\python.exe scripts\seed_db.py
.\.venv313\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

### 2. Frontend Setup & Start (new PowerShell terminal)
```powershell
cd C:\Users\ABHISHEK\Documents\MahaYatra\frontend
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.
