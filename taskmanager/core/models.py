from .exceptions import ValidationError


class User:
    def __init__(self, id, name, email, role="collaborator"):
        name = name.strip()
        email = email.strip()
        role = role.strip()

        if not name:
            raise ValidationError("El nombre no puede estar vacío.")
        if not email or "@" not in email:
            raise ValidationError("El correo no es válido.")
        if role not in ("admin", "administrator", "administrador", "collaborator", "colaborador"):
            raise ValidationError("El rol no es válido.")

        self.id = id
        self.name = name
        self.email = email
        self.role = role

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "role": self.role,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data["id"],
            name=data["name"],
            email=data["email"],
            role=data.get("role", "collaborator"),
        )

class Admin(User):
    def __init__(self, id, name, email):
        super().__init__(id=id, name=name, email=email, role="admin")

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data["id"],
            name=data["name"],
            email=data["email"],
        )

class Task:
    def __init__(self, id, title, description, state="pending", assigned_to=None):
        title = title.strip()
        description = description.strip()
        state = state.strip()

        if not title:
            raise ValidationError("El título no puede estar vacío.")
        if not description:
            raise ValidationError("La descripción no puede estar vacía.")
        if state not in ("pending", "en progreso", "completada"):
            raise ValidationError("El estado no es válido.")

        self.id = id
        self.title = title
        self.description = description
        self.state = state
        self.assigned_to = assigned_to

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "state": self.state,
            "assigned_to": self.assigned_to,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data["id"],
            title=data["title"],
            description=data["description"],
            state=data.get("state", "pending"),
            assigned_to=data.get("assigned_to"),
        )
