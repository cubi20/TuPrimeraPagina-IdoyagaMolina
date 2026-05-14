from django.contrib import admin

from blog.models import Categoria, Comentario, Post


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "descripcion")
    search_fields = ("nombre",)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("titulo", "autor", "categoria", "fecha_publicacion")
    list_filter = ("categoria", "fecha_publicacion")
    search_fields = ("titulo", "subtitulo")


@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ("autor", "post", "fecha")
    search_fields = ("texto",)
