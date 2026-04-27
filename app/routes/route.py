from fastapi import APIRouter, Depends
from database.connection import SessionLocal
from sqlalchemy.orm import Session
import schema 
from . import repository

rout = APIRouter(tags=["Methods"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@rout.post("/create_task")
def create_task(task: schema.CreateTask, db: Session =  Depends(get_db)):
    return repository.create(task, db)

@rout.get("/task/{title}")
def get_one_task(title: str, db:Session = Depends(get_db)):
    return repository.get_one(title, db)

@rout.get("/alltask")
def get_all_tasks(db: Session = Depends(get_db)):
    return repository.get_all(db)

@rout.delete("/task/{title}")
def delete_task(title: str, db: Session = Depends(get_db)):
    return repository.delete_by_title(title, db)

@rout.delete("/task/id/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    return repository.delete_by_id(task_id, db)

@rout.patch("/task/{task_id}")
def patch_task(task_id: int, task: schema.TaskUpdate, db: Session = Depends(get_db)):
    return repository.patch(task_id, task, db)