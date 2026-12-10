"""MahaYatra FastAPI Application Entrypoint."""

from collections import defaultdict, deque
from contextlib import asynccontextmanager
import time
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import settings
from app.database import SessionLocal
from app.routers import assistant, auth, calendar, checklists, destinations, expenses, gallery, knowledge, reports, trips
from app.services.rag_service import knowledge_service
from app.services.seed_service import seed_reference_data

_rate_buckets: dict[str, deque[float]] = defaultdict(deque)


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


class RequestSafetyMiddleware:
    """Pure ASGI middleware for payload size limits and sliding-window rate limiting."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        headers = dict(scope.get("headers", []))
        content_length = headers.get(b"content-length", b"").decode("ascii", errors="ignore")
        if content_length.isdigit() and int(content_length) > settings.MAX_REQUEST_BODY_BYTES:
            resp = JSONResponse(status_code=413, content={"detail": "Request payload too large."})
            await resp(scope, receive, send)
            return

        path = scope.get("path", "")
        if path.startswith("/api/") and not path.startswith("/api/gallery/") and path != "/api/health":
            client = scope.get("client")
            client_ip = client[0] if client else "unknown"
            now = time.monotonic()
            bucket = _rate_buckets[client_ip]
            while bucket and now - bucket[0] > 60.0:
                bucket.popleft()
            if len(bucket) >= settings.RATE_LIMIT_PER_MINUTE:
                resp = JSONResponse(status_code=429, content={"detail": "Too many requests. Please slow down."})
                await resp(scope, receive, send)
                return
            bucket.append(now)

        await self.app(scope, receive, send)


app.add_middleware(RequestSafetyMiddleware)


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(assistant.router)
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
