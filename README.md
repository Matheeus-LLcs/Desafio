# Auxilium Technicum

### Sistema Web de Gerenciamento de Chamados

O **Auxilium Technicum** é um sistema web desenvolvido em Python e Django para auxiliar no gerenciamento de chamados de suporte técnico, permitindo organizar solicitações, usuários responsáveis e acompanhar o andamento dos atendimentos.

O projeto foi desenvolvido como atividade acadêmica do curso de Análise e Desenvolvimento de Sistemas.

---

## Funcionalidades

### Gerenciamento de chamados
- Cadastro de chamados.
- Listagem de chamados.
- Visualização dos detalhes.
- Edição de chamados.
- Exclusão de chamados.
- Alteração do status.

### Gerenciamento de usuários
- Cadastro de usuários.
- Listagem de usuários.
- Edição de usuários.
- Exclusão de usuários.
- Validação de campos obrigatórios.
- Verificação de e-mails duplicados.

### Segurança e validações
- Proteção CSRF nos formulários.
- Validação de dados.
- Tratamento de registros inexistentes.
- Confirmação antes da exclusão.

## Tecnologias utilizadas

- Python
- Django
- HTML5
- CSS3
- Bootstrap 5
- SQLite

## Status dos chamados

O sistema trabalha com três status:

- **Pendente:** chamado aguardando atendimento.
- **Em processo:** chamado em atendimento.
- **Entregue:** chamado finalizado.

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/Matheeus-LLcs/Desafio.git
```

### 2. Entrar na pasta do projeto

```bash
cd Desafio
```

### 3. Criar um ambiente virtual

```bash
python -m venv venv
```

### 4. Ativar o ambiente virtual

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 5. Instalar o Django

```bash
pip install django
```

### 6. Executar as migrações

```bash
python manage.py migrate
```

### 7. Iniciar o servidor

```bash
python manage.py runserver
```

Acesse no navegador:

```text
http://127.0.0.1:8000/
```

## Testes automatizados

O projeto possui testes automatizados utilizando o `TestCase` do Django.

Para executar:

```bash
python manage.py test chamados
```

## Objetivo acadêmico

Desenvolver uma aplicação web completa utilizando o framework Django, aplicando conceitos de programação, banco de dados, operações CRUD, relacionamentos entre modelos, validações e desenvolvimento de interfaces web.

## 🤖 Uso de Inteligência Artificial

Durante o desenvolvimento do Auxilium Technicum, foi utilizada Inteligência Artificial (ChatGPT) como ferramenta de apoio ao aprendizado e à construção do projeto.

A IA auxiliou em atividades como:

- Esclarecimento de dúvidas sobre Python e Django.
- Orientação na implementação das funcionalidades.
- Identificação e correção de erros.
- Apoio na estruturação dos templates HTML e na estilização com Bootstrap.
- Sugestões de melhorias na organização e na interface do sistema.

A utilização da IA ocorreu como apoio ao processo de desenvolvimento, contribuindo para o aprendizado e para a resolução de problemas durante a construção da aplicação.

---

**Auxilium Technicum — Organização e eficiência no suporte técnico.**