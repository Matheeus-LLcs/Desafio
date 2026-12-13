from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_chamados, name='lista_chamados'),
    path('novo/', views.cadastrar_chamado, name='cadastrar_chamado'),
    path('chamado/<int:id>/', views.visualizar_chamado, name='visualizar_chamado'),
    path('chamado/<int:id>/editar/', views.editar_chamado, name='editar_chamado'),
    path('chamado/<int:id>/excluir/', views.excluir_chamado, name='excluir_chamado'),
]