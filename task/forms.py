from django import forms

from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        # fields = "__all__"
        fields = ["title", "description", "state", "assigned_to"]
