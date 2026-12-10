# MahaYatra — Upgrade Implementation Plan

This plan follows the exact execution order (Phases A–O) while preserving 100% of existing features, APIs, datasets, and the untouched original `MahaYatra` project.

## Phase-by-Phase Execution Plan

1. **Phase A & B — Audit & Protection (Current)**
   - Complete audit & inventory docs in `docs/`.
   - Verify `MahaYatra` original directory is untouched.
   - Fix `frontend/src/api/client.ts` to use `import.meta.env.VITE_API_BASE_URL ?? ''` instead of the hardcoded live Render URL so local dev talks to `127.0.0.1:8000` via Vite proxy.
   - Create `.env.example` and separate local dev config.

2. **Phase C–E — Database & API Compatibility**
   - Upgrade Pydantic schemas from `class Config` to `ConfigDict(from_attributes=True)`.
   - Add `User` model (`users` table) and additive `owner_user_id` column on `trips` (nullable, preserving all existing trips).
   - Add rate-limiting/request-size safety middleware and clean error handling.

3. **Phase F — Authentication & 4 Demo Accounts**
   - Implement Argon2 + JWT (`core/security.py`, `core/dependencies.py`, `services/auth_service.py`, `routers/auth.py`).
   - Seed 4 demo accounts (1 admin + 3 normal users) with unique strong generated passwords stored only as Argon2 hashes in the dev DB; write plaintext demo credentials to `docs/DEMO_ACCOUNT_CREDENTIALS.txt` (gitignored).
   - Protect private user trips (`owner_user_id` scoping; admin can inspect all) while keeping public discovery (`/api/destinations/*`, `/api/gallery/*`, `/api/health`) accessible.
   - Add `AuthContext.tsx`, `LoginPage.tsx`, and `ProtectedRoute.tsx` on the frontend.

4. **Phase G–I — LLM, Chunked RAG, LangChain & LangGraph**
   - `document_chunking_service.py`: ~800-token chunks with ~120-token overlap, preserving headings/paragraphs and rich metadata (`destination_id`, `title`, `category`, `chunk_index`, `source`).
   - Upgrade `rag_service.py` to support both existing `mahayatra_knowledge` collection and new chunked collection `mahayatra_knowledge_chunks` with metadata filtering & TF-IDF fallback.
   - `llm_service.py`: Local Ollama integration (`OLLAMA_BASE_URL`, `OLLAMA_MODEL`) with health check, timeout handling, and transparent fallback when Ollama is not running.
   - `langchain_service.py`: Genuine LangChain prompt templates, retriever integration, and grounded QA chain.
   - `workflows/rag_workflow.py` & `workflows/trip_planning_workflow.py`: Genuine LangGraph `StateGraph` workflows with typed state, real nodes, and conditional edges.
   - Expose `/api/assistant/status`, `/api/assistant/ask`, and `/api/trips/smart-plan` (or integrate workflow into `/api/trips/preview` / `/api/assistant/plan-explain` without breaking existing `/api/trips/preview` contract).

5. **Phase J & K — Existing Modules, UI/UX & VS Code**
   - Add AI Travel Assistant UI on `HomePage.tsx` / `PlannerPage.tsx` showing grounded answers + retrieved source cards.
   - Upgrade `pdf_generator.py` with page numbers (`canvas`), cleaner formatting, and verified-source footer.
   - Add `.vscode/settings.json`, `.vscode/extensions.json`, `.vscode/launch.json`, and update root `README.md`.

6. **Phase L–N — Testing, Documentation & Review**
   - Run full `pytest` suite (existing + new upgrade tests), `tsc -b && vite build`, and live local server checks.
   - Complete all required presentation & technical docs in `docs/` (`SYSTEM_ARCHITECTURE.md`, `DEMO_PRESENTATION_GUIDE.md`, `FINAL_UPGRADE_REPORT.md`, etc.) with accurate Mermaid diagrams.
   - Present completed local project for your review before any deployment step.
