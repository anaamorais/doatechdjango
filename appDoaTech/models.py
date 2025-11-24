from django.db import models
from django.contrib.auth.models import User

class Instituicao(models.Model):
    nome = models.CharField(max_length=200)
    endereco = models.CharField(max_length=255)
    chave_pix = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)

    def __str__(self):
        return self.nome


class Doador(models.Model):
    nome = models.CharField(max_length=200)
    email = models.EmailField()
    telefone = models.CharField(max_length=20)

    def __str__(self):
        return self.nome


class Doacao(models.Model):
    instituicao = models.ForeignKey(Instituicao, on_delete=models.CASCADE)
    doador = models.ForeignKey(Doador, on_delete=models.CASCADE)
    data = models.DateField()
    chave_cupom = models.CharField(max_length=100)
    identifica = models.BooleanField(default=False)

    def __str__(self):
        return f"Doação de {self.doador.nome} para {self.instituicao.nome} em {self.data}"
    

#Criar o perfil

class Perfil(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="perfil")
    telefone = models.CharField(max_length=20, blank=True, null=True)
    cpf = models.CharField(max_length=14, unique=True)
    data_nascimento = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.user.first_name or self.user.username
    
    
