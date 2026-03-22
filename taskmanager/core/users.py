import os

from .base import get_all, get_id, create
from .exceptions import DuplicateDataError
from .models import User

try:
    from ..db.queries import USER_QUERIES
except ImportError:
    from db.queries import USER_QUERIES

def list_users():
    return get_all(USER_QUERIES["get_all"])

def get_user(id):
    return get_id(USER_QUERIES["get_by_id"], id)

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
    saved_user = create(
        USER_QUERIES["create"],
        (user.name, user.email, user.role),
    )
    return saved_user
