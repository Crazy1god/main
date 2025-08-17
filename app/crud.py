from sqlalchemy.orm import Session
from . import models, schemas
import logging

logging.basicConfig(level=logging.INFO)

def create_submission(db: Session, submission: schemas.SubmissionCreate):
    db_obj = models.Submission(
        title=submission.title,
        payload=submission.payload
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def get_submission(db: Session, submission_id: str):
    return db.query(models.Submission).get(submission_id)  # ✨ Используем get

def get_submissions(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Submission).offset(skip).limit(limit).all()

def update_submission(db: Session, submission_id: str, data: schemas.SubmissionUpdate):
    db_obj = get_submission(db, submission_id)
    if not db_obj:
        logging.warning(f"Submission with id {submission_id} not found")  # ✨ Логируем
        return None
    update_data = data.dict(exclude_unset=True)  # ✨ Получаем только установленные поля
    for key, value in update_data.items():  # ✨ Обновляем поля
        setattr(db_obj, key, value)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def delete_submission(db: Session, submission_id: str):
    db_obj = get_submission(db, submission_id)
    if not db_obj:
        logging.warning(f"Submission with id {submission_id} not found")  # ✨ Логируем
        return False
    db.delete(db_obj)
    db.commit()
    return True