from django.urls import path

from messages_app.views import bandeja_entrada, bandeja_enviados, enviar_mensaje, ver_mensaje

urlpatterns = [
    path("", bandeja_entrada, name="bandeja_entrada"),
    path("enviados/", bandeja_enviados, name="bandeja_enviados"),
    path("nuevo/", enviar_mensaje, name="enviar_mensaje"),
    path("<int:pk>/", ver_mensaje, name="ver_mensaje"),
]
