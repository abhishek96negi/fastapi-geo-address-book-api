from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager

from src.db.session import engine
from src.models import address as address_models
from src.api.routers import addresses
from src.core.logger import setup_logger

logger = setup_logger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create DB tables
    logger.info("Initializing database tables...")
    address_models.Base.metadata.create_all(bind=engine)
    logger.info("Database tables initialized.")
    yield
    logger.info("Shutting down application...")

app = FastAPI(
    title="Address Book API",
    description="A minimalist REST API for an Address Book using FastAPI and SQLite.",
    version="1.0.0",
    lifespan=lifespan
)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

app.include_router(addresses.router)

@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}
