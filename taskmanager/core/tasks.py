import os

from .base import get_all, get_id, create, update, delete
from .exceptions import DuplicateDataError, ValidationError
from .models import Task
from ..db.queries import TASK_QUERIES

def list_tasks():
    return get_all(TASK_QUERIES["get_all"])

def get_task(id):
    return get_id(TASK_QUERIES["get_by_id"], id)

def create_task(title, description):
    tasks = list_tasks()
    normalized_title = title.strip().lower()

    for task in tasks:
        if task["title"].strip().lower() == normalized_title:
            raise DuplicateDataError("Ya existe una tarea con ese título.")

    if tasks:
        id = tasks[-1]["id"] + 1
    else:
        id = 1

    task = Task(id=id, title=title, description=description)
    saved_task = create(
        TASK_QUERIES["create"],
        (task.title, task.description, task.state, task.assigned_to),
    )
    return saved_task

def assign_task(task_id, user_id):
    return update(TASK_QUERIES["assign"], (user_id, task_id))

def update_state_task(task_id, new_state):
    Task(id=task_id, title="valid", description="valid", state=new_state)
    return update(TASK_QUERIES["update_state"], (new_state, task_id))

def delete_task(task_id):
    return delete(TASK_QUERIES["delete"], task_id)
