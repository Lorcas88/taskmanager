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
        
    return {
        "title": f"Listado de {entity_plural}",
        "title_create": f"Crear {entity}",
        "create_url_name": f"task:create_{model_name}",
        "edit_url_name": f"task:update_{model_name}",
        "delete_url_name": f"task:delete_{model_name}",
        "no_values": f"No hay {entity_plural} inscritos.",
        "rows": rows,
        "columns": [
            {"name": f.name, "label": f.verbose_name}
            for f in model._meta.fields
            if not f.auto_created
        ],
        "colspan": len(columns) + 2,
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

class TaskDeleteView(BaseDeleteView, DeleteView):
    model = Task
    allowed_roles = ["admin"]
    success_message = "Tarea eliminada exitosamente."
    success_url = reverse_lazy("task:index_task")
    template_name = "task/crud.html"
