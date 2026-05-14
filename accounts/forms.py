import re

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from accounts.models import Profile


def validar_email_estricto(email):
    """
    Validación estricta de email: exige TLD de al menos 2 letras.
    Rechaza casos como 'user@galal' o 'user@dominio' (sin punto + TLD).
    """
    patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.match(patron, email):
        raise forms.ValidationError(
            "Ingresá un email válido (ejemplo: usuario@dominio.com)."
        )
    return email


class RegistroForm(UserCreationForm):
    """Formulario de registro: pide username, email y password (x2)."""
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={"class": "form-control"}))

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for nombre in ("username", "password1", "password2"):
            self.fields[nombre].widget.attrs.update({"class": "form-control"})

    def clean_email(self):
        email = self.cleaned_data["email"]
        validar_email_estricto(email)
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Ya existe un usuario con ese email.")
        return email


class EditarUsuarioForm(forms.ModelForm):
    """Edición de los datos básicos del User."""
    class Meta:
        model = User
        fields = ("first_name", "last_name", "email")
        widgets = {
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
        }

    def clean_email(self):
        email = self.cleaned_data["email"]
        validar_email_estricto(email)
        # Permitir mantener el propio email, pero no usar uno de otro usuario
        if User.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("Ya existe otro usuario con ese email.")
        return email


class EditarProfileForm(forms.ModelForm):
    """Edición del perfil extendido."""
    class Meta:
        model = Profile
        fields = ("avatar", "bio", "link", "fecha_nacimiento")
        widgets = {
            "bio": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "link": forms.URLInput(attrs={"class": "form-control"}),
            "fecha_nacimiento": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        }
