from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlmodel import Session, select
from app.database import get_session
from app.models.idea import Idea, IdeaStatus
from app.models.content import GeneratedContent
from app.services.generation import GenerationService
from app.services.distribution import DistributionService
from typing import List

router = APIRouter(prefix="/content", tags=["content"])
gen_service = GenerationService()
dist_service = DistributionService()

@router.post("/generate/{idea_id}", response_model=GeneratedContent)
async def generate_for_idea(idea_id: int, session: Session = Depends(get_session)):
    idea = session.get(Idea, idea_id)
    if not idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    
    if idea.status != IdeaStatus.APPROVED:
        raise HTTPException(status_code=400, detail="Idea must be approved before generation")
    
    idea.status = IdeaStatus.GENERATING
    session.add(idea)
    session.commit()
    
    content = await gen_service.generate_content(idea, session)
    
    idea.status = IdeaStatus.COMPLETE
    session.add(idea)
    session.commit()
    
    return content

@router.post("/post/{content_id}")
async def post_content(content_id: int, session: Session = Depends(get_session)):
    content = session.get(GeneratedContent, content_id)
    if not content:
        raise HTTPException(status_code=404, detail="Content not found")
    
    results = await dist_service.distribute_to_all(content)
    return {"results": results}

@router.get("/", response_model=List[GeneratedContent])
def get_all_content(session: Session = Depends(get_session)):
    return session.exec(select(GeneratedContent)).all()
