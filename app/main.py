from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import os

from . import crud, schemas, models, dependencies  # ✨ Импортируем dependencies
from .database import engine

app = FastAPI(title="My API", version="1.0.0")

@app.on_event("startup")
def on_startup():
    models.Base.metadata.create_all(bind=engine)  # ✨ Используем engine

@app.get("/health")
def health():
    return {"status": "ok", "time": "2025-08-17T11:24:00Z"}

@app.post("/api/v1/submitData", response_model=schemas.SubmissionRead, status_code=201)
def create_submission(submission: schemas.SubmissionCreate, db: Session = Depends(dependencies.get_database_session)):  # ✨ Используем dependencies.get_database_session
    return crud.create_submission(db, submission)

@app.get("/api/v1/submitData/{submission_id}", response_model=schemas.SubmissionRead)
def read_submission(submission_id: str, db: Session = Depends(dependencies.get_database_session)):  # ✨ Используем dependencies.get_database_session
    obj = crud.get_submission(db, submission_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Submission not found")
    return obj

@app.get("/api/v1/submitData")
def list_submissions(skip: int = 0, limit: int = 10, db: Session = Depends(dependencies.get_database_session)):  # ✨ Используем dependencies.get_database_session
    items = crud.get_submissions(db, skip=skip, limit=limit)
    total = db.query(models.Submission).count()
    return {
        "items": items,
        "pagination": {
            "limit": limit,
            "offset": skip,
            "total": total
        }
    }

@app.patch("/api/v1/submitData/{submission_id}", response_model=schemas.SubmissionRead)
def update_submission(submission_id: str, submission: schemas.SubmissionUpdate, db: Session = Depends(dependencies.get_database_session)):  # ✨ Используем dependencies.get_database_session
    obj = crud.update_submission(db, submission_id, submission)
    if not obj:
        raise HTTPException(status_code=404, detail="Not found")
    return obj

@app.delete("/api/v1/submitData/{submission_id}", status_code=204)
def delete_submission(submission_id: str, db: Session = Depends(dependencies.get_database_session)):  # ✨ Используем dependencies.get_database_session
    success = crud.delete_submission(db, submission_id)
    if not success:
        raise HTTPException(status_code=404, detail="Not found")
    return None