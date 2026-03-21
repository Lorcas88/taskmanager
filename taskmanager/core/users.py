users = []

def register_user(name, email, role="collaborator"):
    user = {
        "id": len(users) + 1,
        "name": name,
        "email": email,
        "role": role
    }
    users.append(user)
    return user

def list_users():
    return users