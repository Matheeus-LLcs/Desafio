from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('chamados/', views.lista_chamados, name='lista_chamados'),
    path('novo/', views.cadastrar_chamado, name='cadastrar_chamado'),
    path('chamado/<int:id>/', views.visualizar_chamado, name='visualizar_chamado'),
    path('chamado/<int:id>/editar/', views.editar_chamado, name='editar_chamado'),
    path('chamado/<int:id>/excluir/', views.excluir_chamado, name='excluir_chamado'),

    path('usuarios/', views.lista_usuarios, name='lista_usuarios'),
    path('usuarios/novo/', views.cadastrar_usuario, name='cadastrar_usuario'),
    path('usuarios/<int:id>/editar/', views.editar_usuario, name='editar_usuario'),
    path('usuarios/<int:id>/excluir/', views.excluir_usuario, name='excluir_usuario'),
]