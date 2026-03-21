from storage import save_task, read_tasks, update_row_task

def create_task(title, description):
    tasks = read_tasks()
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "description": description,
        "state": "pending",
        "assigned_to": None
    }
    save_task(task)
    return task

def list_tasks():
    return read_tasks()

def assign_task(task_id, user_id):
    return update_row_task(task_id, 4, user_id)

def update_state_task(task_id, new_state):
    return update_row_task(task_id, 3, new_state)