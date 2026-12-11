from django.db import models

class Usuario(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    setor = models.CharField(max_length=100)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome

class Chamado(models.Model):
    titulo = models.CharField(max_length=150)
    descricao = models.TextField()
    usuario = models.ForeignKey(Usuario, 
    on_delete=models.CASCADE, related_name='chamados')

    def __str__(self):
        return self.titulo