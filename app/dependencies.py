from sqlalchemy.orm import Session
from .database import get_db  # ✨ Импортируем функцию get_db из database.py

def get_database_session():
    """
    Dependency для получения сессии базы данных.
    """
    db = next(get_db())
    try:
        yield db
    finally:
        db.close()