from typing import Optional
from langchain.tools import tool
import requests
import time


@tool
def create_task(
    title: str,
    description: Optional[str] = None,
    priority: Optional[str] = "medium",  # low | medium | high
    status: Optional[str] = "pending",   # pending | in_progress | completed
    deadline: Optional[str] = None,      # ISO format: "2025-12-31T23:59:59"
    completed: Optional[bool] = False,
) -> dict:
    """
    Create a new task.

    Args:
        title: Task title (required)
        description: Optional task description
        priority: Task priority - 'low', 'medium', or 'high' (default: 'medium')
        status: Task status - 'pending', 'in_progress', or 'completed' (default: 'pending')
        deadline: Optional deadline in ISO format (e.g. '2025-12-31T23:59:59')
        completed: Whether the task is completed (default: False)
    """
    payload = {
        "title": title,
        "description": description,
        "priority": priority,
        "status": status,
        "deadline": deadline,
        "completed": completed,
    }

    # Strip keys with None values to respect exclude_unset behavior on the API side
    payload = {k: v for k, v in payload.items() if v is not None}
    time.sleep(0.5)
    response = requests.post(
        "http://localhost:8000/create_task",
        json=payload,
    )
    response.raise_for_status()
    return response.json()


@tool
def show_all_task() -> list:
    """
    Retrieve and show all tasks from the database.
    Use this when the user wants to see, list, or get all their tasks.
    """
    time.sleep(0.5)
    response = requests.get("http://localhost:8000/alltask")
    response.raise_for_status()
    return response.json()

@tool
def delete_task(title:str) -> dict:
    """
    Delete a task by its title or partial title.
    Use this when the user wants to delete or remove a task.
    Even if the user provides a partial title, it will still find and delete the task.
    """
    time.sleep(0.5)
    response = requests.delete(f"http://localhost:8000/task/{title}")
    response.raise_for_status()
    return response.json()

@tool
def delete_task_by_id(task_id: int) -> dict:
    """
    Delete a task by its ID.
    Use this when the user provides a task ID to delete,
    or when multiple tasks have similar titles and deletion by title is ambiguous.
    """
    response = requests.delete(f"http://localhost:8000/task/id/{task_id}")
    response.raise_for_status()
    return response.json()

@tool
def update_task(
    task_id: int,
    title: Optional[str] = None,
    description: Optional[str] = None,
    priority: Optional[str] = None, 
    status: Optional[str] = None, 
    deadline: Optional[str] = None,
    completed: Optional[bool] = None,
) -> dict:
    
    """
    Update an existing task by its ID.
    Use this when the user wants to update, change, or modify a task.
    Only the fields provided will be updated, the rest will remain unchanged.
    """

    payload = {
        "title": title,
        "description": description,
        "priority": priority,
        "status": status,
        "deadline": deadline,
        "completed": completed,
    }

    payload = {k: v for k, v in payload.items() if v is not None}
    response = requests.patch(
        f"http://localhost:8000/task/{task_id}",
        json=payload,
    )
    response.raise_for_status()
    return response.json()

@tool
def search_one_task_by_title(title: str) -> dict:
    """
    Search and retrieve a single task by its title or partial title.
    Use this when the user wants to find, view, or get details of a specific task.
    If multiple tasks match, the user will be asked to be more specific.
    """
    time.sleep(0.5)
    response = requests.get(f"http://localhost:8000/task/{title}")
    response.raise_for_status()
    return response.json()



tools = [create_task, show_all_task, delete_task, update_task, search_one_task_by_title, delete_task_by_id]
