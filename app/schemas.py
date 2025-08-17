from pydantic import BaseModel
from typing import Dict, Optional
from datetime import datetime
from uuid import UUID

class SubmissionBase(BaseModel):
    title: str
    payload: Dict

class SubmissionCreate(SubmissionBase):
    pass

class SubmissionUpdate(BaseModel):
    title: Optional[str]
    payload: Optional[Dict]

class SubmissionRead(SubmissionBase):
    id: UUID  # ✨ Используем UUID
    created_at: datetime  # ✨ Используем datetime
    updated_at: datetime  # ✨ Используем datetime

    class Config:
        from_attributes = True  # ✨ Используем from_attributes