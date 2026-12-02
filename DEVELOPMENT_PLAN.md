# MahaYatra — Phased Development Plan

## Phase 1: Workspace Inspection, Architecture & Environment Setup
- Inspect OS, disk space, Python, Node.js, npm, Git, and workspace contents.
- Initialize `SYSTEM_ARCHITECTURE.md`, `DEVELOPMENT_PLAN.md`, `ANTIGRAVITY_PROGRESS.md`.
- Create `backend/.venv313` using Python 3.13.17.
- Define compatible backend dependencies (`requirements.txt`) and initialize the React + TypeScript + Vite + Tailwind CSS frontend project.

## Phase 2: Master Datasets, Schemas & Validation
- Research and verify official Maharashtra Tourism, ASI, Ministry of Culture, Maharashtra Forest Department, and Maharashtra Directorate of Archaeology & Museums sources.
- Create curated JSON datasets across all 11 dataset groups (`destinations`, `trip_planner`, `budget`, `travel_guide`, `expenses`, `checklists`, `calendar`, `gallery`, `reports`, `sources`, `rag_knowledge`) with **exactly 75 unique Maharashtra destinations**.
- Build `backend/scripts/validate_datasets.py` enforcing schema compliance, zero `null`s, zero duplicates, valid foreign keys, and clean verification tags.
- Produce `DATA_QUALITY_REPORT.md`, `DATA_DICTIONARY.md`, and `DATA_SOURCES.md`.

## Phase 3: Backend, SQLite Database, Seeding & Hybrid RAG
- Implement SQLAlchemy models, Pydantic schemas, database initialization, and idempotent seeding (`backend/scripts/seed_db.py`).
- Implement deterministic services:
  - Smart rule-based trip planner (supporting any starting location in India, non-duplicate attraction scheduling, duration constraints, and editable/regenerable itineraries).
  - Budget calculator (verified vs. estimated costs, missing entry-fee safety).
  - Unified group expense splitter, settlement calculator, and actual-vs-estimated tracker.
  - Travel checklist service, calendar & overlap validator, ReportLab PDF generator.
- Implement Hybrid RAG (`rag_service.py`) using ChromaDB + `sentence-transformers/all-MiniLM-L6-v2` with grounded source citations and graceful fallback.
- Expose all FastAPI routers and verify with `pytest`.

## Phase 4: Frontend Implementation & Full-Stack Integration
- Build responsive React + TypeScript + Tailwind CSS UI covering all 11 agreed modules:
  - Landing/Dashboard, Destination Explorer, Explore the Place (Detail + Official Sources), Smart Trip Planner, Budget Calculator, My Trips, Group Expense Splitter & Actual Tracker, Travel Report Generator, Travel Checklist, Travel Calendar, Destination Gallery, Best Time to Visit.
- Connect every module directly to FastAPI endpoints with loading, empty, error, and confirmation states.

## Phase 5: End-to-End Verification, Documentation & Final Delivery
- Run full backend pytest suite, dataset validation, RAG indexing test, frontend production build (`npm run build`), and end-to-end API + UI integration workflow tests.
- Fix any discovered issues and re-run tests.
- Complete final docs (`README.md`, `SETUP_GUIDE.md`, `DATABASE_SCHEMA.md`, `TEST_REPORT.md`) and final progress log.
