# Existing Technology Stack

Verified from `backend/requirements.txt`, `backend/.venv313`, and `frontend/package.json`:

## Backend
- **Python:** 3.13.17 (`backend/.venv313`)
- **Web Framework:** FastAPI `0.115.6` + Uvicorn `0.34.0`
- **ORM & Validation:** SQLAlchemy `2.0.36`, Pydantic `2.14.4`, Pydantic Settings `2.7.1`
- **Databases:** SQLite (local `backend/mahayatra.db`), PostgreSQL driver `psycopg[binary] >=3.2,<4`, MySQL driver `PyMySQL >=1.1,<2`
- **AI / Retrieval:** ChromaDB `1.5.9`, Sentence Transformers `6.3.0` (`all-MiniLM-L6-v2`), Scikit-learn `1.9.1` (`TfidfVectorizer` fallback)
- **PDF Generation:** ReportLab `4.2.5`
- **Testing & Validation:** Pytest `8.3.4`, `jsonschema 4.23.0`, `httpx 0.28.1`

## Frontend
- **Runtime / Build:** Node.js `v24.13.0`, npm `11.6.2`, Vite `^6.0.5`, TypeScript `~5.6.2`
- **UI & Routing:** React `^18.3.1`, React Router DOM `^7.1.1`, Tailwind CSS `^3.4.17`, Lucide React `^0.468.0`

## Planned Zero-Cost Additions (Upgrade)
- **Authentication:** `argon2-cffi`, `PyJWT`
- **LLM Integration:** Local **Ollama** HTTP/Python integration (open-source models, ₹0 cost) with graceful fallback when Ollama is offline
- **Orchestration:** **LangChain** (`langchain-core`, `langchain-community`, `langchain-text-splitters`, `langchain-ollama`) + **LangGraph** (`langgraph`)
