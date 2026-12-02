# MahaYatra Test Report

## 1. Dataset Validation (`backend/scripts/validate_datasets.py`)
- **Result**: PASSED (exit code 0)
- **Scope**: 47 JSON files under `backend/data/`, 75 destinations, 9 categories, 14 official sources
- **Checks**: Zero null values, 75 unique destination IDs, valid category & source foreign keys, unverified entry fees never marked as INR 0.

## 2. Backend Pytest Suite (`backend/tests/test_api.py`)
- **Command**: `backend\.venv313\Scripts\pytest.exe -v`
- **Result**: **5 passed** in `14.13s`
- **Tests Verified**:
  1. `test_health_and_destinations_count` — Health check, 75 unique destinations, 9 categories
  2. `test_destination_detail_and_official_sources` — Ajanta Caves detail, verified ASI fee (INR 40), official source URLs
  3. `test_unverified_entry_fee_not_treated_as_free` — Kanheri Caves unverified fee flagged separately, no duplicate itinerary items
  4. `test_full_trip_lifecycle_expenses_checklist_calendar_pdf` — Trip creation, editing, duplication, calendar overlap detection, group member addition, equal expense split, settlement recording, checklist toggling & custom items, ReportLab A4 PDF header verification (`%PDF`)
  5. `test_gallery_and_knowledge_search` — 75 gallery entries, category SVG fallback endpoint, RAG knowledge search returning `dest-ajanta-caves`

## 3. Frontend TypeScript & Vite Build (`frontend/`)
- **Command**: `npm run build` (`tsc -b && vite build`)
- **Result**: PASSED (exit code 0, built in 2.56s)
- **Output**: `dist/index.html` (0.50 kB), `dist/assets/index-Djf47Vzm.css` (26.19 kB), `dist/assets/index-CAqzU_y4.js` (290.09 kB)
