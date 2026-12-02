# MahaYatra — System Architecture

## 1. Overview

**MahaYatra** is a full-stack Maharashtra Tourism Discovery & Smart Trip Planning Platform built from scratch inside `C:\Users\ABHISHEK\Documents\MahaYatra`.

The platform combines:
- **Curated Master Datasets (JSON)** with strict JSON Schema validation (zero `null` values, zero fabricated facts/prices/URLs, explicit verification status and source attribution).
- **FastAPI + SQLAlchemy + SQLite Backend** providing REST APIs for discovery, smart rule-based trip planning, deterministic budget calculations, unified group expense splitting & actual expense tracking, travel checklists, travel calendar, destination galleries, best-time-to-visit guidance, official sources, hybrid RAG knowledge retrieval, and ReportLab PDF report generation.
- **Hybrid Retrieval (SQLite + ChromaDB + Sentence Transformers)** using `sentence-transformers/all-MiniLM-L6-v2` (with graceful TF-IDF/keyword fallback if model weights cannot be downloaded offline) for grounded semantic retrieval with source citations. Deterministic workflows (budgets, expense splits, date validation) strictly use SQLite + Python domain services, never RAG.
- **React + TypeScript + Vite + Tailwind CSS Frontend** integrated end-to-end with backend APIs.

---

## 2. Directory Structure

```text
MahaYatra/
├── backend/
│   ├── .venv313/                  # Python 3.13.17 dedicated virtual environment
│   ├── app/
│   │   ├── main.py                # FastAPI entrypoint, CORS, lifespan seeding
│   │   ├── config.py              # Environment & path settings
│   │   ├── database.py            # SQLAlchemy engine, session, Base
│   │   ├── models/                # SQLAlchemy ORM models (reference + user data)
│   │   ├── schemas/               # Pydantic v2 request/response schemas
│   │   ├── routers/               # Modular FastAPI routers
│   │   ├── services/              # Deterministic planners, calculators, PDF, RAG
│   │   └── utils/                 # Validation, error handling, helpers
│   ├── data/                      # Feature-wise curated JSON master datasets
│   │   ├── destinations/
│   │   ├── trip_planner/
│   │   ├── budget/
│   │   ├── travel_guide/
│   │   ├── expenses/
│   │   ├── checklists/
│   │   ├── calendar/
│   │   ├── gallery/
│   │   ├── reports/
│   │   ├── sources/
│   │   └── rag_knowledge/
│   ├── scripts/                   # Validation, seeding, backup, RAG indexing scripts
│   ├── tests/                     # Pytest backend & integration test suites
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── api/                   # Typed API client & error handling
│   │   ├── components/            # Shared UI, navigation, modals, image fallbacks
│   │   ├── pages/                 # All agreed feature modules
│   │   ├── types/                 # Shared TypeScript interfaces
│   │   └── App.tsx
│   ├── package.json
│   └── vite.config.ts
├── docs/                          # Technical & data documentation
├── SYSTEM_ARCHITECTURE.md
├── DEVELOPMENT_PLAN.md
├── ANTIGRAVITY_PROGRESS.md
└── README.md
```

---

## 3. Core Architectural Principles

1. **Single Source of Truth for IDs**: All 75 Maharashtra destinations share stable unique IDs (e.g., `dest-ajanta-caves`) across JSON datasets, SQLite tables, ChromaDB metadata, API responses, and frontend routes.
2. **Idempotent Seeding & User Data Protection**: Seeding reads curated JSON datasets and upserts reference tables without modifying or deleting user-created trips, itineraries, expenses, settlements, or checklist progress.
3. **Strict Data Integrity**:
   - No `null` values in curated JSON datasets (unavailable optional fields are omitted).
   - Verified prices and official sources are explicitly tagged (`verified` vs `estimated`) with units and currency (`INR`).
   - Missing entry fees are never silently treated as `0` / free; they are marked as unverified/variable and excluded from guaranteed exact totals or flagged clearly.
4. **Unified Expense & Budget System**:
   - A single unified expense module links `Trip` -> `TripMember`, `TripExpense`, `ExpenseShare`, and `Settlement`, comparing actual recorded spending directly against `TripBudgetEstimate` categories.
5. **Deterministic vs. Semantic Separation**:
   - Trip scheduling, budget math, split calculations, settlement simplification, and calendar overlap checks run purely in deterministic Python services backed by SQLite.
   - ChromaDB + Sentence Transformers serve grounded destination knowledge Q&A with explicit source references.

---

## 4. Database & API Architecture

### SQLite Tables
- **Reference Tables (seeded from JSON)**: `destinations`, `destination_categories`, `attractions`, `source_records`, `destination_sources`, `destination_images`, `checklist_templates`
- **Operational User Tables (persistent)**: `trips`, `trip_destinations`, `itinerary_items`, `trip_budgets`, `trip_members`, `trip_expenses`, `expense_shares`, `settlements`, `trip_checklist_items`

### API Surface (`/api/v1/...`)
- `GET /health` — Service & DB health check
- `/api/v1/destinations` — List/search/filter 75 destinations, categories, detail bundle, gallery, best-time guidance, official sources
- `/api/v1/trips` — CRUD, duplicate, smart itinerary generation, itinerary item edits, regeneration
- `/api/v1/budget` — Deterministic category-wise estimate + actual vs. estimated breakdown
- `/api/v1/expenses` — Unified group members, expenses (equal/custom split), balances, who-owes-whom, settlements
- `/api/v1/checklists` — Templates, trip checklist items, toggle/add/delete
- `/api/v1/calendar` — Trip calendar entries, date validation, overlap detection
- `/api/v1/reports` — ReportLab PDF generation & download for any saved trip
- `/api/v1/knowledge` — Hybrid SQLite + ChromaDB grounded retrieval with citations
