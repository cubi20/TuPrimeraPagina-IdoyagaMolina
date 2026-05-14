from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.shortcuts import redirect, render

from accounts.forms import EditarProfileForm, EditarUsuarioForm, RegistroForm
from accounts.models import Profile


def registro(request):
    """Registro de un nuevo usuario. Logea al usuario al terminar."""
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            login(request, user)
            return redirect("inicio")
    else:
        form = RegistroForm()
    return render(request, "accounts/registro.html", {"form": form})


@login_required
def ver_perfil(request):
    """Muestra los datos del perfil del usuario logueado."""
    profile, _ = Profile.objects.get_or_create(user=request.user)
    return render(request, "accounts/perfil.html", {"profile": profile})


@login_required
def editar_perfil(request):
    """Edición combinada de User + Profile."""
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form_user = EditarUsuarioForm(request.POST, instance=request.user)
        form_profile = EditarProfileForm(request.POST, request.FILES, instance=profile)
        if form_user.is_valid() and form_profile.is_valid():
            form_user.save()
            form_profile.save()
            return redirect("perfil")
    else:
        form_user = EditarUsuarioForm(instance=request.user)
        form_profile = EditarProfileForm(instance=profile)

    return render(request, "accounts/editar_perfil.html", {
        "form_user": form_user,
        "form_profile": form_profile,
    })


@login_required
def cambiar_password(request):
    """Cambio de contraseña del usuario logueado."""
    if request.method == "POST":
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            # Mantener la sesión activa después de cambiar la pw
            update_session_auth_hash(request, user)
            return redirect("perfil")
    else:
        form = PasswordChangeForm(request.user)
    return render(request, "accounts/cambiar_password.html", {"form": form})
