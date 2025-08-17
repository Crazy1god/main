from sqlalchemy import Column, String, DateTime, JSON, Index
import uuid
from datetime import datetime
from .database import Base

class Submission(Base):
    __tablename__ = "submissions"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String(255), nullable=False, index=True)  # ✨ Добавили индекс и ограничили длину
    payload = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)  # ✨ Используем callable
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)  # ✨ Используем callable

    Index('title_index', title)  # ✨ Альтернативный способ добавить индекс