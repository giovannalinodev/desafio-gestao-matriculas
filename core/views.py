from django.db import connection, models
from django.db.models import Sum
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render

from .models import Aluno, Curso, Matricula


def painel(request):
    contagens = {
        "alunos": Aluno.objects.count(),
        "cursos_ativos": Curso.objects.filter(status=Curso.ATIVO).count(),
        "matriculas_pagas": Matricula.objects.filter(status=Matricula.PAGO).count(),
        "matriculas_pendentes": Matricula.objects.filter(status=Matricula.PENDENTE).count(),
    }
    matriculas = (
        Matricula.objects.select_related("aluno", "curso")
        .all()
        .order_by("-data_matricula")[:10]
    )
    return render(request, "painel.html", {"contagens": contagens, "matriculas": matriculas})


def historico_aluno(request, aluno_id):
    aluno = get_object_or_404(Aluno, pk=aluno_id)
    matriculas = aluno.matriculas.select_related("curso")
    totais = matriculas.aggregate(
        total_pago=Sum("curso__valor_inscricao", filter=models.Q(status=Matricula.PAGO)),
        total_pendente=Sum("curso__valor_inscricao", filter=models.Q(status=Matricula.PENDENTE)),
    )
    return render(
        request,
        "historico_aluno.html",
        {"aluno": aluno, "matriculas": matriculas, "totais": totais},
    )


def relatorio_financeiro(request):
    matriculas = Matricula.objects.select_related("aluno", "curso")
    totais = matriculas.aggregate(
        total_pago=Sum("curso__valor_inscricao", filter=models.Q(status=Matricula.PAGO)),
        total_pendente=Sum("curso__valor_inscricao", filter=models.Q(status=Matricula.PENDENTE)),
    )
    por_aluno = (
        matriculas.values("aluno__id", "aluno__nome")
        .annotate(
            total_pago=Sum("curso__valor_inscricao", filter=models.Q(status=Matricula.PAGO)),
            total_pendente=Sum("curso__valor_inscricao", filter=models.Q(status=Matricula.PENDENTE)),
        )
        .order_by("aluno__nome")
    )
    return render(
        request,
        "relatorio_financeiro.html",
        {"matriculas": matriculas, "totais": totais, "por_aluno": por_aluno},
    )


def api_relatorio_financeiro(request):
    # SQL bruto para JOIN + agregação
    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT a.id, a.nome,
                   SUM(CASE WHEN m.status = %s THEN c.valor_inscricao ELSE 0 END) AS total_pago,
                   SUM(CASE WHEN m.status = %s THEN c.valor_inscricao ELSE 0 END) AS total_pendente
            FROM core_aluno a
            LEFT JOIN core_matricula m ON m.aluno_id = a.id
            LEFT JOIN core_curso c ON m.curso_id = c.id
            GROUP BY a.id, a.nome
            ORDER BY a.nome
            """,
            [Matricula.PAGO, Matricula.PENDENTE],
        )
        linhas = cursor.fetchall()
    dados = [
        {
            "aluno_id": r[0],
            "nome": r[1],
            "total_pago": float(r[2] or 0),
            "total_pendente": float(r[3] or 0),
        }
        for r in linhas
    ]
    return JsonResponse({"financeiro": dados})
