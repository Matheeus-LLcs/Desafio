from django.shortcuts import render, redirect, get_object_or_404
from .models import Chamado, Usuario


def lista_chamados(request):
    chamados = Chamado.objects.all()

    return render(request, 'chamados/lista_chamados.html', {
        'chamados': chamados
    })


def cadastrar_chamado(request):
    usuarios = Usuario.objects.all()

    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descricao = request.POST.get('descricao')
        usuario_id = request.POST.get('usuario')

        usuario = get_object_or_404(Usuario, id=usuario_id)

        Chamado.objects.create(
            titulo=titulo,
            descricao=descricao,
            usuario=usuario
        )

        return redirect('lista_chamados')

    return render(request, 'chamados/form_chamado.html', {
        'usuarios': usuarios
    })


def visualizar_chamado(request, id):
    chamado = get_object_or_404(Chamado, id=id)

    return render(request, 'chamados/detalhes_chamado.html', {
        'chamado': chamado
    })


def editar_chamado(request, id):
    chamado = get_object_or_404(Chamado, id=id)
    usuarios = Usuario.objects.all()

    if request.method == 'POST':
        chamado.titulo = request.POST.get('titulo')
        chamado.descricao = request.POST.get('descricao')

        usuario_id = request.POST.get('usuario')
        chamado.usuario = get_object_or_404(Usuario, id=usuario_id)

        chamado.status = request.POST.get('status')

        chamado.save()

        return redirect('lista_chamados')

    return render(request, 'chamados/form_editar.html', {
        'chamado': chamado,
        'usuarios': usuarios
    })


def excluir_chamado(request, id):
    chamado = get_object_or_404(Chamado, id=id)

    if request.method == 'POST':
        chamado.delete()
        return redirect('lista_chamados')

    return render(request, 'chamados/confirmar_exclusao.html', {
        'chamado': chamado
    })