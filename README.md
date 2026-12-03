# Saúde Fácil — Assistente de Saúde (Pré-Triagem)

Projeto desenvolvido em **Django** como parte da atividade **AVA2 - Implementação Django com o PI (Projeto Integrador) da UC: Engenharia de Software**.

## Sobre o Projeto

Esta aplicação implementa a tela de **Pré-Triagem (Assistente de Saúde)** do sistema **Saúde Fácil**. O objetivo da funcionalidade é orientar o paciente na escolha da especialidade médica mais adequada com base nos sintomas informados, seja selecionando opções rápidas ou digitando o que está sentindo.

### Integração com o Banco de Dados

- **Tabela `SintomaOpcao` (Leitura/Consulta):** armazena os sintomas rápidos exibidos na tela, a especialidade médica sugerida e a mensagem de orientação.
- **Tabela `MensagemTriagem` (Escrita/Armazenamento):** registra o histórico da conversa entre paciente e assistente, a especialidade indicada e a data/hora de cada mensagem.
- **Django Admin:** utilizado para gerenciar os sintomas cadastrados e visualizar os atendimentos gravados no banco SQLite.

### Navegação

A barra inferior permite navegar entre as telas **Início**, **Marcar** (Assistente de Pré-Triagem), **Consultas** e **Perfil**.

## Tecnologias Utilizadas

- **Python 3**
- **Django** (rotas `urls.py`, `views.py`, `models.py`, `templates`, `admin.py`)
- **SQLite** (banco de dados padrão do Django)
- **HTML5 e CSS3**

## Estrutura Principal

```text
setup/
├── manage.py
├── db.sqlite3
├── setup/
│   ├── settings.py
│   └── urls.py
└── triagem/
    ├── admin.py
    ├── models.py
    ├── urls.py
    ├── views.py
    └── templates/
        └── triagem/
            ├── assistente.html
            ├── inicio.html
            ├── consultas.html
            └── perfil.html
```

## Como Rodar o Projeto

1. **Clone o repositório e entre na pasta:**
   ```bash
   git clone https://github.com/thurzzinho/tela-django.git
   cd tela-django
   ```

2. **Crie e ative o ambiente virtual:**
   - No Windows (PowerShell):
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```

3. **Instale o Django:**
   ```bash
   pip install django
   ```

4. **Entre na pasta do projeto Django e rode as migrações:**
   ```bash
   cd setup
   python manage.py migrate
   ```

5. **Inicie o servidor:**
   ```bash
   python manage.py runserver
   ```

6. **Acesse no navegador:**
   - Tela principal (Assistente de Saúde): `http://127.0.0.1:8000/`
   - Painel administrativo: `http://127.0.0.1:8000/admin/`
