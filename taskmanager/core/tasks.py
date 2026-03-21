from base import get_all, get_id, create, update, delete
import os

# Obtener la ruta base del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# Ruta de los archivos
TASKS_FILE = os.path.join(BASE_DIR, "data", "tasks.json")

def list_tasks():
    return get_all(TASKS_FILE)

def get_task(id):
    return get_id(TASKS_FILE, id)

def create_task(title, description):
    tasks = list_tasks()
    if tasks:
        id = tasks[-1]["id"] + 1
    else:
        id = 1

    task = {
        "id": id,
        "title": title,
        "description": description,
        "state": "pending",
        "assigned_to": None
    }
    create(TASKS_FILE, task)
    return task

def assign_task(task_id, user_id):
    return update(TASKS_FILE, task_id, {"assigned_to": user_id})

def update_state_task(task_id, new_state):
    return update(TASKS_FILE, task_id, {"state": new_state})

def delete_task(task_id):
    delete(TASKS_FILE, task_id)