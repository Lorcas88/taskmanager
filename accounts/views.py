from datetime import date, datetime

from django.conf import settings
from django.shortcuts import redirect
from django.contrib.auth import get_user_model
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .mixins import RoleRequiredMixin
from .forms import RegisterForm, AdminUserCreationForm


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

def build_table_config(model, object_list, fields=None):
    entity = model._meta.verbose_name
    entity_plural = model._meta.verbose_name_plural

    all_fields = {f.name: f for f in model._meta.fields if not f.auto_created}

    if fields:
        columns = []
        for entry in fields:
            if isinstance(entry, tuple):
                name, label = entry
            else:
                name = entry
                label = all_fields[name].verbose_name if name in all_fields else name
            columns.append({"name": name, "label": label.capitalize()})
    else:
        columns = [{"name": f.name, "label": f.verbose_name} for f in all_fields.values()]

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
    action_count = 2
        
    return {
        "title": f"Listado de {entity_plural}",
        "title_create": f"Crear {entity}",
        "create_url_name": f"accounts:create_{model_name}",
        "edit_url_name": f"accounts:update_{model_name}",
        "assign_url_name": None,
        "update_state_url_name": None,
        "delete_url_name": f"accounts:delete_{model_name}",
        "no_values": f"No hay {entity_plural} inscritos.",
        "rows": rows,
        "columns": columns,
        "action_count": action_count,
        "colspan": len(columns) + action_count,
    }


# =============== BASE =============== #
class BaseCrudView(RoleRequiredMixin):
    template_name = "accounts/crud.html"

class BaseCreateUpdateView(SuccessMessageMixin, BaseCrudView):
    pass

class BaseDeleteView(SuccessMessageMixin, BaseCrudView, DeleteView):
    pass

class BaseEntityListView(RoleRequiredMixin, ListView):
    template_name = "accounts/index.html"
    list_display = None  # None = show all

    # https://docs.djangoproject.com/en/6.0/ref/class-based-views/mixins-simple/#django.views.generic.base.ContextMixin.get_context_data
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["table_config"] = build_table_config(
            self.model,
            context["object_list"],
            fields=self.list_display,
        )
        return context
    


# Create your views here.
class RegisterView(SuccessMessageMixin, CreateView):
    User = get_user_model()
    model = User
    form_class = RegisterForm
    success_message = "Se ha registrado exitosamente."
    success_url = reverse_lazy(settings.LOGIN_URL)
    template_name = "accounts/register.html"
    
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect(settings.LOGIN_REDIRECT_URL)
        return super().dispatch(request, *args, **kwargs)

    def form_invalid(self, form):
        form.add_error(None, "Hubo un error en el registro. Revisa los datos.")
        return super().form_invalid(form)


class UserIndexView(BaseEntityListView):
    model = get_user_model()
    allowed_roles = ["admin"]
    list_display = ["username", "email", "is_active", "role", "date_joined"]


class UserCreateView(BaseCreateUpdateView, CreateView):
    model = get_user_model()
    allowed_roles = ["admin"]
    form_class = AdminUserCreationForm
    success_url = reverse_lazy("accounts:index_user")
    extra_context = { "title": "Crear usuario" }
    success_message = "Usuario creado exitosamente."

class UserUpdateView(BaseCreateUpdateView, UpdateView):
    model = get_user_model()
    allowed_roles = ["admin"]
    form_class = AdminUserCreationForm
    success_url = reverse_lazy("accounts:index_user")    
    extra_context = { "title": "Modificar usuario" }
    success_message = "Usuario modificado exitosamente."

class UserDeleteView(BaseDeleteView, DeleteView):
    model = get_user_model()
    allowed_roles = ["admin"]
    success_message = "Usuario eliminado exitosamente."
    success_url = reverse_lazy("accounts:index_user")
    template_name = "accounts/crud.html"
