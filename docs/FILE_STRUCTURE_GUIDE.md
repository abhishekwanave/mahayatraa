# MahaYatra — File Structure Guide

## Existing Project Structure

| File / Folder | Purpose | Main Responsibility |
|---|---|---|
| `backend/app/main.py` | FastAPI entrypoint | App lifecycle, CORS, router registration, `/api/health` |
| `backend/app/config.py` | Configuration | Paths (`DATA_DIR`, `DB_PATH`, `CHROMA_DIR`, `REPORTS_DIR`), `DATABASE_URL` normalization |
| `backend/app/database.py` | DB engine & session | SQLAlchemy engine, SQLite FK pragma, `SessionLocal`, `get_db` |
| `backend/app/models/destination.py` | ORM models | `DestinationCategory`, `OfficialSource`, `Destination`, `DestinationAttraction`, `DestinationImage` |
| `backend/app/models/trip.py` | ORM models | `Trip`, `TripDestination`, `ItineraryItem`, `TripBudget` |
| `backend/app/models/expense.py` | ORM models | `TripMember`, `TripExpense`, `ExpenseShare`, `Settlement` |
| `backend/app/models/checklist.py` | ORM model | `TripChecklistItem` |
| `backend/app/schemas/*.py` | Pydantic schemas | Request/response validation for destinations, trips, expenses, checklists |
| `backend/app/routers/destinations.py` | API routes | `/api/destinations/*` (categories, filters, list, detail) |
| `backend/app/routers/trips.py` | API routes | `/api/trips/*` (preview, CRUD, regenerate, duplicate) |
| `backend/app/routers/expenses.py` | API routes | `/api/trips/{id}/members`, `/expenses`, `/settlements` |
| `backend/app/routers/checklists.py` | API routes | `/api/checklists/*` |
| `backend/app/routers/calendar.py` | API routes | `/api/calendar/events` (overlap detection) |
| `backend/app/routers/gallery.py` | API routes | `/api/gallery/*` (photos + deterministic SVGs) |
| `backend/app/routers/knowledge.py` | API routes | `/api/knowledge/status`, `/api/knowledge/search` |
| `backend/app/routers/reports.py` | API routes | `/api/reports/trip/{id}/pdf` |
| `backend/app/services/seed_service.py` | Seeding | Idempotent seeding of 75 destinations, 9 categories, 14+ sources |
| `backend/app/services/trip_planner.py` | Business logic | Distance estimation & deterministic day-wise itinerary |
| `backend/app/services/budget_calculator.py` | Business logic | 6-category cost calculation & pocket-friendly alternatives |
| `backend/app/services/expense_splitter.py` | Business logic | Equal/custom split math & greedy settlement simplification |
| `backend/app/services/checklist_service.py` | Business logic | Category-aware checklist template attachment |
| `backend/app/services/pdf_generator.py` | PDF service | ReportLab A4 travel dossier generation |
| `backend/app/services/rag_service.py` | RAG service | ChromaDB (`all-MiniLM-L6-v2`) + TF-IDF fallback retrieval |
| `backend/data/` | Verified datasets | JSON datasets for destinations, budget, checklists, RAG knowledge, sources |
| `backend/static/destination_photos/` | Local assets | 24 verified destination photographs |
| `backend/tests/test_api.py` | Test suite | Existing 6-test backend verification suite |
| `frontend/src/App.tsx` | Router | 12 React Router routes |
| `frontend/src/api/client.ts` | API client | Typed `fetch` wrapper for all backend endpoints |
| `frontend/src/components/Layout.tsx` | App shell | Header, responsive nav, footer |
| `frontend/src/pages/*.tsx` | Pages | 12 feature pages (`HomePage`, `ExplorePage`, `PlannerPage`, etc.) |
| `frontend/src/types/index.ts` | TypeScript types | Shared interfaces matching backend schemas |

## Planned New Files (Upgrade)

### Backend
| File | Purpose | Main Responsibility |
|---|---|---|
| `backend/app/core/security.py` | Security utilities | Argon2 password hashing, JWT creation & verification |
| `backend/app/core/dependencies.py` | FastAPI dependencies | `get_current_user`, `get_optional_user`, `require_admin` |
| `backend/app/models/user.py` | ORM model | `User` table (`id`, `username`, `email`, `role`, `password_hash`, etc.) |
| `backend/app/schemas/auth.py` | Pydantic schemas | Login, token, user profile, password/account responses |
| `backend/app/routers/auth.py` | API routes | `/api/auth/login`, `/api/auth/logout`, `/api/auth/me`, `/api/auth/users` (admin) |
| `backend/app/routers/assistant.py` | API routes | `/api/assistant/ask` (RAG QA), `/api/assistant/status`, `/api/assistant/plan-explain` |
| `backend/app/services/auth_service.py` | Auth logic | User lookup, credential verification, 4 demo accounts seeding |
| `backend/app/services/llm_service.py` | LLM service | Ollama client, availability check, timeout & fallback handling |
| `backend/app/services/document_chunking_service.py` | Chunking | Heading/paragraph-aware ~800-token chunking with ~120-token overlap & metadata |
| `backend/app/services/langchain_service.py` | LangChain | Prompt templates, Chroma retriever wrapper, structured/grounded chains |
| `backend/app/workflows/rag_workflow.py` | LangGraph | Stateful RAG QA graph (query → retrieve → relevance check → context → LLM → validate) |
| `backend/app/workflows/trip_planning_workflow.py` | LangGraph | Stateful Smart Trip Planner graph (validate → retrieve → itinerary → budget → consistency → format) |
| `backend/tests/test_upgrade.py` | Upgrade tests | Auth, chunking, RAG, LLM fallback, LangChain, LangGraph, and regression tests |

### Frontend & Workspace
| File | Purpose | Main Responsibility |
|---|---|---|
| `frontend/src/context/AuthContext.tsx` | Auth state | JWT storage, current user, login/logout helpers |
| `frontend/src/pages/LoginPage.tsx` | Login UI | Sign-in form + demo account role selector info (no hardcoded secrets) |
| `frontend/src/components/ProtectedRoute.tsx` | Route guard | Redirects unauthenticated users on protected pages |
| `frontend/src/components/TravelAssistantWidget.tsx` | AI Assistant UI | Grounded RAG + LLM Q&A panel with source citations |
| `.env.example` / `backend/.env.example` | Config template | Safe local dev environment variables template |
| `.vscode/settings.json` & `extensions.json` & `launch.json` | VS Code | Python interpreter, formatting, dual backend/frontend launch configs |
