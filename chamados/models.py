from django.db import models

class Usuario(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    setor = models.CharField(max_length)
    data_cadastro = models.DateTimeField(auto_now_add=True)