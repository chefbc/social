from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.models.idea import Idea, IdeaStatus
from typing import List

router = APIRouter(prefix="/ideas", tags=["ideas"])

@router.post("/", response_model=Idea)
def create_idea(idea: Idea, session: Session = Depends(get_session)):
    session.add(idea)
    session.commit()
    session.refresh(idea)
    return idea

@router.get("/", response_model=List[Idea])
def get_ideas(session: Session = Depends(get_session)):
    ideas = session.exec(select(Idea)).all()
    return ideas

@router.get("/{idea_id}", response_model=Idea)
def get_idea(idea_id: int, session: Session = Depends(get_session)):
    idea = session.get(Idea, idea_id)
    if not idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    return idea

@router.patch("/{idea_id}", response_model=Idea)
def update_idea(idea_id: int, idea_update: dict, session: Session = Depends(get_session)):
    db_idea = session.get(Idea, idea_id)
    if not db_idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    
    for key, value in idea_update.items():
        if hasattr(db_idea, key):
            setattr(db_idea, key, value)
            
    session.add(db_idea)
    session.commit()
    session.refresh(db_idea)
    return db_idea

@router.delete("/{idea_id}")
def delete_idea(idea_id: int, session: Session = Depends(get_session)):
    idea = session.get(Idea, idea_id)
    if not idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    session.delete(idea)
    session.commit()
    return {"message": "Idea deleted successfully"}
