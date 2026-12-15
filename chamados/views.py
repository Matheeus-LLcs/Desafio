from django.shortcuts import render, redirect, get_object_or_404
from .models import Chamado, Usuario
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

def dashboard(request):
    total_chamados = Chamado.objects.count()

    pendentes = Chamado.objects.filter(status='pendente').count()

    em_processo = Chamado.objects.filter(status='em_processo').count()

    entregues = Chamado.objects.filter(status='entregue').count()

    chamados_recentes = Chamado.objects.all().order_by('-id')[:5]

    return render(request, 'chamados/dashboard.html', {
        'total_chamados': total_chamados,
        'pendentes': pendentes,
        'em_processo': em_processo,
        'entregues': entregues,
        'chamados_recentes': chamados_recentes,
    })


def lista_chamados(request):
    chamados = Chamado.objects.all()

    return render(request, 'chamados/lista_chamados.html', {
        'chamados': chamados
    })


def cadastrar_chamado(request):
    usuarios = Usuario.objects.all()
    erro = None

    if request.method == 'POST':
        titulo = request.POST.get('titulo', '').strip()
        descricao = request.POST.get('descricao', '').strip()
        usuario_id = request.POST.get('usuario', '').strip()

        if not titulo or not descricao or not usuario_id:
            erro = 'Todos os campos são obrigatórios.'
        else:
            usuario = get_object_or_404(Usuario, id=usuario_id)

            Chamado.objects.create(
                titulo=titulo,
                descricao=descricao,
                usuario=usuario
            )

            return redirect('lista_chamados')

        return render(request, 'chamados/form_chamado.html', {
            'usuarios': usuarios,
            'erro': erro,
            'titulo': titulo,
            'descricao': descricao
        })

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
    erro = None

    if request.method == 'POST':
        titulo = request.POST.get('titulo', '').strip()
        descricao = request.POST.get('descricao', '').strip()
        usuario_id = request.POST.get('usuario', '').strip()
        status = request.POST.get('status', '').strip()

        status_validos = ['pendente', 'em_processo', 'entregue']

        if not titulo or not descricao or not usuario_id or not status:
            erro = 'Todos os campos são obrigatórios.'
        elif status not in status_validos:
            erro = 'Selecione um status válido.'
        else:
            usuario = get_object_or_404(Usuario, id=usuario_id)

            chamado.titulo = titulo
            chamado.descricao = descricao
            chamado.usuario = usuario
            chamado.status = status
            chamado.save()

            return redirect('lista_chamados')

        return render(request, 'chamados/form_editar.html', {
            'chamado': chamado,
            'usuarios': usuarios,
            'erro': erro,
            'titulo': titulo,
            'descricao': descricao,
            'usuario_selecionado': usuario_id,
            'status_selecionado': status
        })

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

def lista_usuarios(request):
    usuarios = Usuario.objects.all()

    return render(request, 'chamados/lista_usuarios.html', {
        'usuarios': usuarios
    })

def cadastrar_usuario(request):

    erro = None

    if request.method == 'POST':

        nome = request.POST.get('nome', '').strip()
        email = request.POST.get('email', '').strip()
        setor = request.POST.get('setor', '').strip()

        if not nome or not email or not setor:
            erro = 'Todos os campos são obrigatórios.'

        else:
            try:
                validate_email(email)

                if Usuario.objects.filter(email__iexact=email).exists():
                    erro = 'Este e-mail já está cadastrado.'

            except ValidationError:
                erro = 'Digite um endereço de e-mail válido.'

        if erro:
            return render(request, 'chamados/form_usuario.html', {
                'erro': erro,
                'nome': nome,
                'email': email,
                'setor': setor
            })

        Usuario.objects.create(
            nome=nome,
            email=email,
            setor=setor
        )

        return redirect('lista_usuarios')

    return render(request, 'chamados/form_usuario.html')

def editar_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    erro = None

    if request.method == 'POST':

        nome = request.POST.get('nome', '').strip()
        email = request.POST.get('email', '').strip()
        setor = request.POST.get('setor', '').strip()

        if not nome or not email or not setor:
            erro = 'Todos os campos são obrigatórios.'

        else:
            try:
                validate_email(email)

                if Usuario.objects.filter(email__iexact=email).exclude(id=usuario.id).exists():
                    erro = 'Este e-mail já está cadastrado.'

            except ValidationError:
                erro = 'Digite um endereço de e-mail válido.'

        if erro:
            return render(request, 'chamados/form_editar_usuario.html', {
                'usuario': usuario,
                'erro': erro,
                'nome': nome,
                'email': email,
                'setor': setor
            })

        usuario.nome = nome
        usuario.email = email
        usuario.setor = setor

        usuario.save()

        return redirect('lista_usuarios')

    return render(request, 'chamados/form_editar_usuario.html', {
        'usuario': usuario
    })

def excluir_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)

    if request.method == 'POST':
        usuario.delete()
        return redirect('lista_usuarios')

    return render(request, 'chamados/confirmar_exclusao_usuario.html', {
        'usuario': usuario
    })