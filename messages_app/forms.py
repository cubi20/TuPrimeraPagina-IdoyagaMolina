from django import forms
from django.contrib.auth.models import User

from messages_app.models import Mensaje


class MensajeForm(forms.ModelForm):
    class Meta:
        model = Mensaje
        fields = ("destinatario", "asunto", "cuerpo")
        widgets = {
            "destinatario": forms.Select(attrs={"class": "form-select"}),
            "asunto": forms.TextInput(attrs={"class": "form-control"}),
            "cuerpo": forms.Textarea(attrs={"class": "form-control", "rows": 5}),
        }

    def __init__(self, *args, usuario_actual=None, **kwargs):
        super().__init__(*args, **kwargs)
        # No te podés mandar mensajes a vos mismo
        if usuario_actual is not None:
            self.fields["destinatario"].queryset = User.objects.exclude(pk=usuario_actual.pk)
