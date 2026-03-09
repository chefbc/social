from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from contextlib import asynccontextmanager
import logging
from app.database import create_db_and_tables

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Setup templates
templates = Jinja2Templates(directory="app/templates")

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting up: Initializing database tables...")
    create_db_and_tables()
    yield
    logger.info("Shutting down...")

from app.api import trends, ideas, content

app = FastAPI(
    title="Social Media Automation Hub",
    description="Automating trend discovery, content generation, and multi-platform posting.",
    version="0.1.0",
    lifespan=lifespan
)

app.include_router(trends.router)
app.include_router(ideas.router)
app.include_router(content.router)

@app.get("/dashboard", tags=["ui"])
async def dashboard(request: Request):
    return templates.TemplateResponse("ideas.html", {"request": request})

@app.get("/health", tags=["system"])
async def health_check():
    return {"status": "healthy", "service": "social-media-hub"}

@app.get("/", tags=["system"])
async def root():
    return {"message": "Welcome to the Social Media Automation Hub API"}
