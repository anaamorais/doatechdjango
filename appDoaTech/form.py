from django import forms
from .models import Instituicao, Doador, Doacao, User, Perfil
from django.contrib.auth.forms import UserCreationForm


class InstituicaoForm(forms.ModelForm):
    class Meta:
        model = Instituicao
        fields = ['nome', 'endereco', 'chave_pix', 'telefone']


class DoadorForm(forms.ModelForm):
    class Meta:
        model = Doador
        fields = ['nome', 'email', 'telefone']


class DoacaoForm(forms.ModelForm):
    class Meta:
        model = Doacao
        fields = ['instituicao', 'doador', 'data', 'chave_cupom', 'identifica']

class CustomUserCreationForm(UserCreationForm):
    nome_completo = forms.CharField(max_length=150, required=True, label="Nome Completo")
    email = forms.EmailField(required=True, label="Email")
    confirmar_email = forms.EmailField(required=True, label="Confirmar Email")
    telefone = forms.CharField(max_length=20, required=True, label="Telefone")
    cpf = forms.CharField(max_length=14, required=True, label="CPF")
    data_nascimento = forms.DateField(required=True, label="Data de Nascimento", widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = User
        fields = ["nome_completo", "email", "confirmar_email", "telefone", "cpf", "data_nascimento", "password1", "password2"]

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get("email")
        confirmar_email = cleaned_data.get("confirmar_email")
        if email and confirmar_email and email != confirmar_email:
            self.add_error("confirmar_email", "Os emails não coincidem.")
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data["email"]  
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["nome_completo"]
        if commit:
            user.save()
            Perfil.objects.create(
                user=user,
                telefone=self.cleaned_data["telefone"],
                cpf=self.cleaned_data["cpf"],
                data_nascimento=self.cleaned_data["data_nascimento"]
            )
        return user