from fastapi import FastAPI
from contextlib import asynccontextmanager
import logging
from app.database import create_db_and_tables

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting up: Initializing database tables...")
    create_db_and_tables()
    yield
    logger.info("Shutting down...")

from app.api import trends

app = FastAPI(
    title="Social Media Automation Hub",
    description="Automating trend discovery, content generation, and multi-platform posting.",
    version="0.1.0",
    lifespan=lifespan
)

app.include_router(trends.router)

@app.get("/health", tags=["system"])
async def health_check():
    return {"status": "healthy", "service": "social-media-hub"}

@app.get("/", tags=["system"])
async def root():
    return {"message": "Welcome to the Social Media Automation Hub API"}
