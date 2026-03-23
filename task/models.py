from django.db import models
from django.conf import settings

# Create your models here.
class Task(models.Model):
    title = models.CharField("Título", max_length=50)
    description = models.TextField("Descripción")
    state = models.CharField(
        "Estado",
        max_length=20,
        choices=[            
            ('pending', "Pendiente"),
            ('in_progress', "En progreso"),
            ('finished', "Completada")
        ],
        default="pending"
    )
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        verbose_name="Asignado a", 
        on_delete=models.PROTECT,
        null=True,
        blank=True,
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="Creada por",
        on_delete=models.PROTECT,
        related_name="created_tasks"
    )
    created_at = models.DateTimeField("Creado en", auto_now_add=True)
    updated_at = models.DateTimeField("Modificado en", auto_now=True)

    class Meta:
        verbose_name = "tarea"
        verbose_name_plural = "tareas"

    def __str__(self):
        return f"{self.title}"