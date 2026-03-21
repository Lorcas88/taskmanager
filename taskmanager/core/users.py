import os

from .base import get_all, get_id, create
from .exceptions import DuplicateDataError
from .models import User

# Obtener la ruta base del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# Ruta de los archivos
USERS_FILE = os.path.join(BASE_DIR, "data", "users.json")

def list_users():
    return get_all(USERS_FILE)

def get_user(id):
    return get_id(USERS_FILE, id)

def register_user(name, email, role="collaborator"):
    users = list_users()
    normalized_email = email.strip().lower()

    for user in users:
        if user["email"].strip().lower() == normalized_email:
            raise DuplicateDataError("Ya existe un usuario con ese correo.")

    if users:
        id = users[-1]["id"] + 1
    else:
        id = 1

    user = User(id=id, name=name, email=email, role=role)
    create(USERS_FILE, user.to_dict())
    return user.to_dict()
