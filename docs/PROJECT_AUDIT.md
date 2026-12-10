# MahaYatra — Complete Project Audit Report

**Workspace Audited:** `C:\Users\ABHISHEK\Documents\MahaYatra_Original_Backup`  
**Original Protected Directory:** `C:\Users\ABHISHEK\Documents\MahaYatra` (untouched)  
**Git Branch / Status:** `main` (up to date with `origin/main`; untracked local backup files `backend/app/services/rag_service.before_render.py`, `rag_service.py.backup`, `rag_service.py.before_render_fix.bak`, and `mysql/Dockerfile.txt`)  
**Baseline Verification:**
- Backend `pytest backend/tests/test_api.py -v`: **6/6 passed**
- Frontend `npm run build` (`tsc -b && vite build`): **passed**
- Datasets: **75 destinations**, **9 categories**, **75 RAG knowledge documents**, **24 verified local photos + 51 SVG fallbacks**

---

## 1. Executive Summary

MahaYatra is a working full-stack Maharashtra Tourism Discovery & Smart Trip Planning Platform built with **FastAPI + SQLAlchemy + SQLite/PostgreSQL** on the backend, **React 18 + TypeScript + Vite + Tailwind CSS** on the frontend, **ChromaDB + Sentence Transformers (`all-MiniLM-L6-v2`) + TF-IDF fallback** for semantic knowledge search, and **ReportLab** for PDF travel dossier generation.

The existing codebase is clean, modular, and functional across all 11 core tourism modules. However, several major capabilities required for the upgraded intelligent platform are either missing or only partially implemented.

---

## 2. Existing Strengths

- **Rich Verified Dataset:** 75 Maharashtra destinations across 9 categories (`cat-caves`, `cat-forts`, `cat-hill-stations`, `cat-beaches`, `cat-religious-places`, `cat-wildlife-nature`, `cat-waterfalls`, `cat-historical-places`, `cat-cities-heritage`), with official government sources (`OfficialSource`) and verified vs. unverified entry-fee tracking.
- **Deterministic Business Logic:** `trip_planner.py`, `budget_calculator.py`, `expense_splitter.py`, `checklist_service.py`, and `pdf_generator.py` are well-structured and tested.
- **Hybrid RAG Foundation:** `rag_service.py` already initializes ChromaDB (`mahayatra_knowledge` collection) with `all-MiniLM-L6-v2` and falls back to `TfidfVectorizer` if ChromaDB is unavailable or `MAHAYATRA_LIGHTWEIGHT_RAG` is enabled.
- **Clean TypeScript Frontend:** 12 pages, typed API client (`frontend/src/api/client.ts`), and responsive Tailwind UI.

---

## 3. Gaps, Bugs, and Technical Limitations Identified

### 3.1 Critical Configuration & Environment Gaps
1. **Hardcoded Production Backend URL in Frontend:** `frontend/src/api/client.ts` line 16 hardcodes `const API_BASE_URL = 'https://mahayatra-backend-azvc.onrender.com';`. Local frontend development currently hits the live Render backend instead of `http://127.0.0.1:8000` (even though `frontend/vite.config.ts` already defines a `/api` proxy to `http://127.0.0.1:8000`).
2. **Missing `.env.example` and `.env` Separation:** No `.env.example` exists for local development database, JWT secrets, or LLM configuration.
3. **Untracked Backup Files:** `backend/app/services/` contains 3 leftover `.backup` / `.bak` / `.before_render.py` files that clutter the service directory.

### 3.2 Missing Upgraded Capabilities
1. **No Authentication or Authorization:** Zero user accounts, no password hashing, no JWT tokens, and no trip ownership (`user_id`). All `/api/trips`, `/api/expenses`, `/api/checklists`, and `/api/reports` endpoints are completely open.
2. **No LLM Integration:** `ollama` is not installed/integrated, and there is no LLM service for conversational travel Q&A, itinerary explanations, or RAG-grounded answer generation.
3. **No LangChain Integration:** Not installed in `backend/requirements.txt` or `.venv313`.
4. **No LangGraph Workflows:** Not installed; `trip_planner.py` is purely rule-based and `knowledge.py` only returns raw document snippets without a multi-step RAG QA graph.
5. **No Document Chunking in RAG:** `rag_service.py` indexes each of the 75 `knowledge_documents.json` entries as a single flat document without token/character chunking, overlap, or metadata-filtered retrieval.
6. **Pydantic v2 Deprecation Warnings:** 7 schemas (`CategoryOut`, `OfficialSourceOut`, `AttractionOut`, `ImageOut`, `ItineraryItemOut`, `MemberOut`, `ChecklistItemOut`) use deprecated `class Config:` instead of `model_config = ConfigDict(from_attributes=True)`.
7. **VS Code Workspace Config Missing:** No `.vscode/settings.json`, `.vscode/extensions.json`, or `.vscode/launch.json` (and `.gitignore` currently ignores `.vscode/`).

---

## 4. Preservation & Risk Assessment

- **Database Compatibility:** Adding `users` and `user_id` (nullable initially for backward compatibility with existing trips) to `trips` must be additive — never drop existing tables or columns.
- **API Backward Compatibility:** Existing endpoints (`/api/destinations/*`, `/api/trips/*`, `/api/checklists/*`, `/api/calendar/*`, `/api/gallery/*`, `/api/knowledge/*`, `/api/reports/*`) must retain their URLs, HTTP methods, and response shapes.
- **ChromaDB Protection:** Existing `backend/chroma_db` (`mahayatra_knowledge`) must not be deleted; chunked RAG can use a separate versioned collection (e.g., `mahayatra_knowledge_chunks`) while preserving `mahayatra_knowledge` for `/api/knowledge/search` compatibility.
- **Original Project & Production Protection:** `C:\Users\ABHISHEK\Documents\MahaYatra`, production Neon DB, and Render services must never be touched.
