from fastapi import APIRouter, Depends, BackgroundTasks
from sqlmodel import Session, select
from app.database import get_session
from app.models.trend import Trend
from app.services.trends import TrendService
from typing import List

router = APIRouter(prefix="/trends", tags=["trends"])

@router.get("/", response_model=List[Trend])
def get_trends(session: Session = Depends(get_session)):
    trends = session.exec(select(Trend)).all()
    return trends

@router.post("/refresh")
def refresh_trends(background_tasks: BackgroundTasks, session: Session = Depends(get_session)):
    background_tasks.add_task(TrendService.refresh_all_trends, session)
    return {"message": "Trend refresh started in the background"}
