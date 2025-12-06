# Desafio Dev Python — Projeto "desafio" para a TecnoTech

Aplicação Django + DRF para gerenciar alunos, cursos e matrículas, com relatórios HTML e JSON, banco relacional e ambiente dockerizado. Toda a nomenclatura da aplicação foi mantida em português para facilitar a leitura.

## Requisitos
- Docker e Docker Compose

## Como subir o ambiente
```bash
docker-compose up --build
```
Após subir, acesse:
- Frontend (templates simples): http://localhost:8000
- Admin Django: http://localhost:8000/admin (crie um superusuário via `docker-compose run web python manage.py createsuperuser`)
- API DRF: http://localhost:8000/api/

## Endpoints principais (DRF)
- `POST /api/matriculas/{id}/marcar-paga/` — marcar matrícula como paga
- `GET /api/matriculas/?aluno_id=ID` — listar matrículas de um aluno
- `GET /api/matriculas/totais-por-curso/` — total de matrículas por curso
- `GET /api/matriculas/financeiro/` — relatório financeiro (SQL bruto)
- `GET /api/relatorios/financeiro/` — relatório financeiro em JSON
- Documentação Swagger: `/api/docs/`

Relatórios HTML:
- `/` painel geral
- `/financeiro/` financeiro consolidado
- `/alunos/<id>/` histórico do aluno

## Banco de dados
- Arquivo `meu_database.sql` traz o esquema em SQL e uma consulta de exemplo com JOIN e agregação.

## Desenvolver localmente (opcional)
Usando SQLite padrão:
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Dados de demonstração
Opcional: rode o seed para popular com exemplos rápidos (dentro do container ou no ambiente local com deps instaladas):
```bash
python manage.py seed_demo
```
No Docker: `docker-compose run web python manage.py seed_demo`
