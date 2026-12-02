"""MahaYatra FastAPI Application Entrypoint."""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import SessionLocal
from app.routers import calendar, checklists, destinations, expenses, gallery, knowledge, reports, trips
from app.services.rag_service import knowledge_service
from app.services.seed_service import seed_reference_data


@asynccontextmanager
async def lifespan(app: FastAPI):
    db = SessionLocal()
    try:
        seed_reference_data(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Maharashtra Tourism Discovery & Smart Trip Planning Platform API",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(destinations.router)
app.include_router(trips.router)
app.include_router(expenses.router)
app.include_router(checklists.router)
app.include_router(calendar.router)
app.include_router(reports.router)
app.include_router(gallery.router)
app.include_router(knowledge.router)


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "knowledge_mode": knowledge_service.mode,
    }
