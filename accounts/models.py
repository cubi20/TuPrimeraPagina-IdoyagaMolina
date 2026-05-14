from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    """Perfil extendido del User de Django (avatar, bio, etc.)."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    avatar = models.ImageField(upload_to="avatares/", blank=True, null=True)
    bio = models.TextField(max_length=300, blank=True)
    link = models.URLField(blank=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Perfil de {self.user.username}"
