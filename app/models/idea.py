from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, timezone
from typing import Optional, List
from enum import Enum

class IdeaStatus(str, Enum):
    DRAFT = "draft"
    APPROVED = "approved"
    GENERATING = "generating"
    COMPLETE = "complete"

class Idea(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: str
    status: IdeaStatus = Field(default=IdeaStatus.DRAFT)
    
    source_trend_id: Optional[int] = Field(default=None, foreign_key="trend.id")
    
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
