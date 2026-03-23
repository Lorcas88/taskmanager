from django.urls import path

from . import views


app_name = "task"
urlpatterns = [
    # Patients
    path("task/", views.TaskIndexView.as_view(), name="index_task"),
    path("task/create", views.TaskCreateView.as_view(), name="create_task"),
    path("task/update/<int:pk>", views.TaskUpdateView.as_view(), name="update_task"),
    path("task/delete/<int:pk>", views.TaskDeleteView.as_view(), name="delete_task"),
]