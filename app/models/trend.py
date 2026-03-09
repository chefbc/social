from sqlmodel import SQLModel, Field
from datetime import datetime, timezone
from typing import Optional

class Trend(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    platform: str
    topic: str
    volume: Optional[str] = None
    discovered_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
