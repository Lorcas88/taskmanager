from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from . import views


app_name = "accounts"
urlpatterns = [
    path("register/", views.RegisterView.as_view(), name="register"),
    path(
        "login/",
        LoginView.as_view(
            redirect_authenticated_user=True, template_name="accounts/login.html"
        ),
        name="login",
    ),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("users/", views.UserIndexView.as_view(), name="index_user"),
    path("users/create", views.UserCreateView.as_view(), name="create_user"),
    path("users/update/<int:pk>", views.UserUpdateView.as_view(), name="update_user"),
    path("users/delete/<int:pk>", views.UserDeleteView.as_view(), name="delete_user"),
]
