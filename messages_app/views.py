from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from messages_app.forms import MensajeForm
from messages_app.models import Mensaje


@login_required
def bandeja_entrada(request):
    """Mensajes recibidos."""
    mensajes = Mensaje.objects.filter(destinatario=request.user)
    return render(request, "messages_app/bandeja_entrada.html", {"mensajes": mensajes})


@login_required
def bandeja_enviados(request):
    """Mensajes enviados."""
    mensajes = Mensaje.objects.filter(remitente=request.user)
    return render(request, "messages_app/bandeja_enviados.html", {"mensajes": mensajes})


@login_required
def enviar_mensaje(request):
    """Enviar un nuevo mensaje."""
    if request.method == "POST":
        form = MensajeForm(request.POST, usuario_actual=request.user)
        if form.is_valid():
            mensaje = form.save(commit=False)
            mensaje.remitente = request.user
            mensaje.save()
            return redirect("bandeja_enviados")
    else:
        form = MensajeForm(usuario_actual=request.user)
    return render(request, "messages_app/enviar_mensaje.html", {"form": form})


@login_required
def ver_mensaje(request, pk):
    """Ver un mensaje (solo si soy remitente o destinatario)."""
    mensaje = get_object_or_404(Mensaje, pk=pk)
    if request.user not in (mensaje.remitente, mensaje.destinatario):
        return redirect("bandeja_entrada")

    # Marcar como leído si lo abre el destinatario
    if request.user == mensaje.destinatario and not mensaje.leido:
        mensaje.leido = True
        mensaje.save()

    return render(request, "messages_app/ver_mensaje.html", {"mensaje": mensaje})
