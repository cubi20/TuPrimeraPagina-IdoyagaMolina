from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from accounts.views import cambiar_password, editar_perfil, registro, ver_perfil

urlpatterns = [
    path("login/", LoginView.as_view(template_name="accounts/login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("registro/", registro, name="registro"),
    path("perfil/", ver_perfil, name="perfil"),
    path("perfil/editar/", editar_perfil, name="editar_perfil"),
    path("perfil/password/", cambiar_password, name="cambiar_password"),
]
