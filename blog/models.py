from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from ckeditor.fields import RichTextField


class Categoria(models.Model):
    """Categoría temática del post (ej: Pentesting, OSINT, Malware)."""
    nombre = models.CharField(max_length=50, unique=True)
    descripcion = models.CharField(max_length=200, blank=True)

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Post(models.Model):
    """Entrada del blog de ciberseguridad. Modelo principal del proyecto."""
    titulo = models.CharField(max_length=150)
    subtitulo = models.CharField(max_length=200, blank=True)
    contenido = RichTextField()
    imagen = models.ImageField(upload_to="posts/", blank=True, null=True)
    autor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="posts",
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="posts",
    )
    fecha_publicacion = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Post"
        verbose_name_plural = "Posts"
        ordering = ["-fecha_publicacion"]

    def __str__(self):
        return self.titulo

    def get_absolute_url(self):
        return reverse("detalle_post", kwargs={"pk": self.pk})


class Comentario(models.Model):
    """Comentario de un usuario en un post."""
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comentarios")
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    texto = models.TextField(max_length=500)
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-fecha"]

    def __str__(self):
        return f"Comentario de {self.autor.username} en {self.post.titulo}"
