from django.contrib.auth.models import User
from django.db import models


class Mensaje(models.Model):
    """Mensaje privado entre dos usuarios."""
    remitente = models.ForeignKey(User, on_delete=models.CASCADE, related_name="enviados")
    destinatario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="recibidos")
    asunto = models.CharField(max_length=120)
    cuerpo = models.TextField(max_length=1000)
    fecha = models.DateTimeField(auto_now_add=True)
    leido = models.BooleanField(default=False)

    class Meta:
        ordering = ["-fecha"]

    def __str__(self):
        return f"{self.asunto} ({self.remitente} → {self.destinatario})"
