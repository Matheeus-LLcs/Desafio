from django.test import TestCase
from .models import Usuario, Chamado


class UsuarioModelTest(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create(
            nome='Matheus',
            email='matheus@teste.com',
            setor='Tecnologia'
        )

    def test_criacao_usuario(self):
        self.assertEqual(self.usuario.nome, 'Matheus')
        self.assertEqual(self.usuario.email, 'matheus@teste.com')
        self.assertEqual(self.usuario.setor, 'Tecnologia')

    def test_representacao_usuario(self):
        self.assertEqual(str(self.usuario), 'Matheus')


class ChamadoModelTest(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create(
            nome='Matheus',
            email='matheus@teste.com',
            setor='Tecnologia'
        )

        self.chamado = Chamado.objects.create(
            titulo='Computador não liga',
            descricao='O computador não está iniciando.',
            usuario=self.usuario
        )

    def test_criacao_chamado(self):
        self.assertEqual(self.chamado.titulo, 'Computador não liga')
        self.assertEqual(self.chamado.usuario, self.usuario)
        self.assertEqual(self.chamado.status, 'pendente')

    def test_representacao_chamado(self):
        self.assertEqual(str(self.chamado), 'Computador não liga')


class PaginasTest(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create(
            nome='Matheus',
            email='matheus@teste.com',
            setor='Tecnologia'
        )

    def test_pagina_lista_chamados(self):
        resposta = self.client.get('/')
        self.assertEqual(resposta.status_code, 200)

    def test_pagina_lista_usuarios(self):
        resposta = self.client.get('/usuarios/')
        self.assertEqual(resposta.status_code, 200)

    def test_pagina_cadastro_usuario(self):
        resposta = self.client.get('/usuarios/novo/')
        self.assertEqual(resposta.status_code, 200)

    def test_pagina_cadastro_chamado(self):
        resposta = self.client.get('/novo/')
        self.assertEqual(resposta.status_code, 200)