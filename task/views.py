from datetime import date, datetime

from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic.list import ListView
from accounts.mixins import RoleRequiredMixin

from .forms import TaskForm
from .models import Task

def format_cell_value(value):
    if isinstance(value, datetime):
        return value.strftime("%d/%m/%Y %H:%M")
    if isinstance(value, date):
        return value.strftime("%d/%m/%Y")
    return value

def get_field_value(obj, field_name):
    display_method = f"get_{field_name}_display"
    
    if hasattr(obj, display_method):
        return getattr(obj, display_method)()
    
    return getattr(obj, field_name)

def build_table_config(model, object_list):
    entity = model._meta.verbose_name
    entity_plural = model._meta.verbose_name_plural

    columns = [
        {"name": f.name, "label": f.verbose_name}
        for f in model._meta.fields
        if not f.auto_created
    ]

    rows = [
        {
            "pk": obj.pk,
            "cells": [
                format_cell_value(get_field_value(obj, col["name"]))
                for col in columns
            ]
        }
        for obj in object_list
    ]

    model_name = model._meta.model_name
    action_count = 4
        
    return {
        "title": f"Listado de {entity_plural}",
        "title_create": f"Crear {entity}",
        "create_url_name": f"task:create_{model_name}",
        "edit_url_name": f"task:update_{model_name}",
        "assign_url_name": f"task:assign_{model_name}",
        "update_state_url_name": f"task:update_state_{model_name}",
        "delete_url_name": f"task:delete_{model_name}",
        "no_values": f"No hay {entity_plural} inscritos.",
        "rows": rows,
        "columns": [
            {"name": f.name, "label": f.verbose_name}
            for f in model._meta.fields
            if not f.auto_created
        ],
        "action_count": action_count,
        "colspan": len(columns) + action_count,
    }

# =============== BASE =============== #
class BaseCrudView(RoleRequiredMixin):
    template_name = "task/crud.html"

class BaseCreateUpdateView(SuccessMessageMixin, BaseCrudView):
    pass

class BaseDeleteView(SuccessMessageMixin, BaseCrudView, DeleteView):
    pass

class BaseEntityListView(RoleRequiredMixin, ListView):
    template_name = "task/index.html"

    # https://docs.djangoproject.com/en/6.0/ref/class-based-views/mixins-simple/#django.views.generic.base.ContextMixin.get_context_data
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["table_config"] = build_table_config(self.model, context["object_list"])
        return context


# =============== Taks =============== #
class TaskIndexView(BaseEntityListView):
    model = Task
    allowed_roles = ["admin", "collaborator"]

    def get_queryset(self):
        queryset = super().get_queryset()

        if self.request.user.role == "collaborator":
            queryset = queryset.filter(assigned_to=self.request.user)

        return queryset


class TaskCreateView(BaseCreateUpdateView, CreateView):
    model = Task
    allowed_roles = ["admin"]
    form_class = TaskForm
    success_url = reverse_lazy("task:index_task")
    extra_context = { "title": "Crear tarea" }
    success_message = "Tarea creada exitosamente."

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class TaskUpdateView(BaseCreateUpdateView, UpdateView):
    model = Task
    allowed_roles = ["admin"]
    form_class = TaskForm
    success_url = reverse_lazy("task:index_task")    
    extra_context = { "title": "Modificar tarea" }
    success_message = "Tarea modificada exitosamente."

class TaskAssignView(BaseCreateUpdateView, UpdateView):
    model = Task
    allowed_roles = ["admin"]
    fields = ["assigned_to"]
    success_url = reverse_lazy("task:index_task")
    extra_context = { "title": "Asignar tarea" }
    success_message = "Tarea asignada exitosamente."

class TaskStateUpdateView(BaseCreateUpdateView, UpdateView):
    model = Task
    allowed_roles = ["admin", "collaborator"]
    fields = ["state"]
    success_url = reverse_lazy("task:index_task")
    extra_context = { "title": "Actualizar estado de tarea" }
    success_message = "Estado de la tarea actualizado exitosamente."

    def get_queryset(self):
        queryset = super().get_queryset()

        if self.request.user.role == "collaborator":
            queryset = queryset.filter(assigned_to=self.request.user)

        return queryset

class TaskDeleteView(BaseDeleteView, DeleteView):
    model = Task
    allowed_roles = ["admin"]
    success_message = "Tarea eliminada exitosamente."
    success_url = reverse_lazy("task:index_task")
    template_name = "task/crud.html"
