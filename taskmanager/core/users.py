from storage import save_user, read_users

def register_user(name, email, role="collaborator"):
    users = read_users()
    user = {
        "id": len(users) + 1,
        "name": name,
        "email": email,
        "role": role
    }
    save_user(user)
    return user

def list_users():
    return read_users()