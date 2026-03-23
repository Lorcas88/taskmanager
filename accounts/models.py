from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class User(AbstractUser):
    email = models.EmailField("Correo electrónico", max_length=100, unique=True, blank=False)
    role = models.CharField(
        "Rol",
        max_length=20,
        choices=[
            ("admin", "Administrador"),
            ("collaborator", "Colaborador"),
        ],
        default="collaborator"
    )
    