from django.urls import path

from blog.views import (
    PostCreateView, PostDeleteView, PostDetailView, PostListView, PostUpdateView,
    about, agregar_comentario, buscar_post, crear_categoria, inicio, lista_categorias,
)

urlpatterns = [
    path("", inicio, name="inicio"),
    path("about/", about, name="about"),

    # CRUD de posts (rutas en /pages/ como pide la consigna)
    path("pages/", PostListView.as_view(), name="post_list"),
    path("pages/<int:pk>/", PostDetailView.as_view(), name="detalle_post"),
    path("pages/nuevo/", PostCreateView.as_view(), name="crear_post"),
    path("pages/<int:pk>/editar/", PostUpdateView.as_view(), name="editar_post"),
    path("pages/<int:pk>/borrar/", PostDeleteView.as_view(), name="borrar_post"),

    # Comentarios
    path("pages/<int:post_id>/comentar/", agregar_comentario, name="agregar_comentario"),

    # Buscador
    path("buscar/", buscar_post, name="buscar_post"),

    # Categorías (form de inserción de la entrega 3)
    path("categorias/", lista_categorias, name="lista_categorias"),
    path("categoria/nueva/", crear_categoria, name="crear_categoria"),
]
