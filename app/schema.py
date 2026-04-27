from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum


class ChatRequest(BaseModel):
    user: str

class ChatResponse(BaseModel):
    AI: str


class PriorityEnum(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class StatusEnum(str, Enum):
    pending = "pending"
    in_progress = "in_progress"
    completed = "completed"


class CreateTask(BaseModel):
    title: str
    description: Optional[str] = None
    priority: Optional[PriorityEnum] = "medium"
    status: Optional[StatusEnum] = "pending"
    deadline: Optional[datetime] = None
    completed: Optional[bool] = False

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[PriorityEnum] = None
    status: Optional[StatusEnum] = None
    deadline: Optional[datetime] = None
    completed: Optional[bool] = None
