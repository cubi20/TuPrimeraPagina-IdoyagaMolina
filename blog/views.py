"""
Vistas del blog.

Mezcla CBVs (para CRUD de posts) y FBVs (para casos puntuales como búsqueda
o comentarios). Cumple con los requisitos del proyecto final:
  - 2+ Class-Based Views (PostListView, PostDetailView, PostUpdateView, PostDeleteView)
  - 1 Mixin en CBV (LoginRequiredMixin + UserPassesTestMixin)
  - 1 decorador en FBV (@login_required en agregar_comentario)
"""
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from blog.forms import BuscarPostForm, CategoriaForm, ComentarioForm, PostForm
from blog.models import Categoria, Post


# ---------- HOME / ABOUT ----------

def inicio(request):
    """Home: muestra los últimos posts."""
    return render(request, "blog/inicio.html", {"posts": Post.objects.all()[:6]})


def about(request):
    """Página 'Acerca de mí'."""
    return render(request, "blog/about.html")


# ---------- POSTS (CBVs con mixins) ----------

class PostListView(ListView):
    """Listado paginado de todos los posts."""
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    paginate_by = 9


class PostDetailView(DetailView):
    """Detalle de un post + formulario de comentarios."""
    model = Post
    template_name = "blog/post_detail.html"
    context_object_name = "post"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["form_comentario"] = ComentarioForm()
        return contexto


class PostCreateView(LoginRequiredMixin, CreateView):
    """Crear post (solo usuarios logueados)."""
    model = Post
    form_class = PostForm
    template_name = "blog/post_form.html"

    def form_valid(self, form):
        # El autor es siempre el usuario logueado, no se elige
        form.instance.autor = self.request.user
        return super().form_valid(form)


class AutorRequeridoMixin(UserPassesTestMixin):
    """Mixin que solo permite continuar si el usuario es el autor del post."""

    def test_func(self):
        return self.get_object().autor == self.request.user


class PostUpdateView(LoginRequiredMixin, AutorRequeridoMixin, UpdateView):
    """Editar post (solo el autor)."""
    model = Post
    form_class = PostForm
    template_name = "blog/post_form.html"


class PostDeleteView(LoginRequiredMixin, AutorRequeridoMixin, DeleteView):
    """Borrar post (solo el autor)."""
    model = Post
    template_name = "blog/post_confirm_delete.html"
    success_url = reverse_lazy("post_list")


# ---------- CATEGORÍAS (form de inserción que ya pedía la entrega 3) ----------

def crear_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("lista_categorias")
    else:
        form = CategoriaForm()
    return render(request, "blog/crear_categoria.html", {"form": form})


def lista_categorias(request):
    return render(request, "blog/lista_categorias.html", {
        "categorias": Categoria.objects.all(),
    })


# ---------- BUSCADOR ----------

def buscar_post(request):
    """Buscador de posts por título."""
    form = BuscarPostForm(request.GET or None)
    resultados = []
    busqueda_realizada = False

    if form.is_valid() and form.cleaned_data["termino"]:
        termino = form.cleaned_data["termino"]
        resultados = Post.objects.filter(titulo__icontains=termino)
        busqueda_realizada = True

    return render(request, "blog/buscar_post.html", {
        "form": form,
        "resultados": resultados,
        "busqueda_realizada": busqueda_realizada,
    })


# ---------- COMENTARIOS (FBV con decorador) ----------

@login_required
def agregar_comentario(request, post_id):
    """Agregar comentario a un post (solo logueados)."""
    post = get_object_or_404(Post, pk=post_id)
    if request.method == "POST":
        form = ComentarioForm(request.POST)
        if form.is_valid():
            comentario = form.save(commit=False)
            comentario.post = post
            comentario.autor = request.user
            comentario.save()
    return redirect("detalle_post", pk=post.pk)
