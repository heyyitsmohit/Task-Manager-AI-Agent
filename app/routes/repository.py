from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.models import Task
import schema

def create(task: schema.CreateTask, db: Session):
    task_data = task.model_dump(exclude_unset=True)
    new_task = Task(**task_data)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

def get_all(db: Session):
    return db.query(Task).all()

def delete_by_title(title: str, db: Session):
    task = db.query(Task).filter(Task.title.ilike(f"%{title}%")).all()

    if task is None:
        return {"message": f"No task found matching '{title}'"}
    
    if len(task) == 1:
        db.delete(task[0])
        db.commit()
        return {"message": f"Task '{task[0].title}' deleted successfully"}
    
    titles = [t.title for t in task]
    return {"message": f"Multiple tasks found: {titles}. Please be more specific."}

def delete_by_id(task_id: int, db: Session):
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        return {"message": f"No task found with id '{task_id}'"}
    
    db.delete(task)
    db.commit()
        
    return {"message": f"Task '{task.title}' deleted successfully"}
    
def patch(task_id: int, task: schema.TaskUpdate, db: Session):
    existing_task = db.query(Task).filter(Task.id == task_id).first()

    if existing_task is None:
        return {"message": f"Task with id '{task_id}' not found"}

    updated_data = task.model_dump(exclude_unset=True)

    for field, value in updated_data.items():
        setattr(existing_task, field, value)

    db.commit()
    db.refresh(existing_task)

    return existing_task

def get_one(title: str, db: Session):
    task = db.query(Task).filter(Task.title.ilike(f"%{title}%")).all()

    if task is None:
        return {"message": f"No task found matching '{title}'"}
    
    if len(task) == 1:
        return task
    
    tasks = [t for t in task]
    return {"message": "Multiple tasks found, please specify by ID"}