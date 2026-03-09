from sqlmodel import SQLModel, Field
from datetime import datetime, timezone
from typing import Optional

class GeneratedContent(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    idea_id: int = Field(foreign_key="idea.id")
    
    post_text: str
    video_url: Optional[str] = None
    script: Optional[str] = None
    
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
