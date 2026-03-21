import os

# Obtener la ruta base del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# Ruta de los archivos
USERS_FILE = os.path.join(BASE_DIR, "data", "users.txt")
TASKS_FILE = os.path.join(BASE_DIR, "data", "tasks.txt")

# Crear un archivo si no existe
def create_file(dir):
    if not os.path.exists(dir):
        with open(dir, "w") as file:
            pass

# Inicializar archivos del sistela
def initialize_files():
    create_file(USERS_FILE)
    create_file(TASKS_FILE)

# Guardar un registro en el archivo de usuarios
def save_user(user):
    with open(USERS_FILE, "a") as file:
        record = f"{user['id']};{user['name']};{user['email']};{user['role']}\n"
        file.write(record)

# Guardar un registro en el archivo de tareas
def save_task(task):
    with open(TASKS_FILE, "a") as file:
        record = f"{task['id']};{task['title']};{task['description']};{task['state']};{task['assigned_to']}\n"
        file.write(record)

# Leer todos los usuarios desde el archivo
def read_users():
    users = []
    with open(USERS_FILE, "r") as file:
        users = file.readlines()
    return users

# Leer todas las tareas desde el archivo
def read_tasks():
    tasks = []
    with open(TASKS_FILE, "r") as file:
        tasks = file.readlines()            
    return tasks

def update_row_task(task_id, column, new_value):
    line_modified = None
    with open(TASKS_FILE, "r") as file:
        records = file.readlines()

    for i, line in enumerate(records):
        data = line.strip().split(";")
        if int(data[0]) == task_id:
            data[column] = str(new_value)
            records[i] = ";".join(data) + "\n"
            line_modified = records[i]
            break
    
    with open(TASKS_FILE, "w") as file:
        file.writelines(records)

    return line_modified