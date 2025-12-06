from django.db import connection
from django.db.models import Count
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from core.models import Aluno, Curso, Matricula

from .serializers import AlunoSerializer, CursoSerializer, MatriculaSerializer


class AlunoViewSet(viewsets.ModelViewSet):
    queryset = Aluno.objects.all()
    serializer_class = AlunoSerializer


class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer


class MatriculaViewSet(viewsets.ModelViewSet):
    queryset = Matricula.objects.select_related("aluno", "curso").all()
    serializer_class = MatriculaSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        aluno_id = self.request.query_params.get("aluno_id")
        if aluno_id:
            qs = qs.filter(aluno_id=aluno_id)
        return qs

    @action(detail=True, methods=["post"], url_path="marcar-paga")
    def marcar_paga(self, request, pk=None):
        matricula = self.get_object()
        matricula.status = Matricula.PAGO
        matricula.save()
        serializer = self.get_serializer(matricula)
        return Response(serializer.data)

    @action(detail=False, methods=["get"], url_path="totais-por-curso")
    def totais_por_curso(self, request):
        dados = (
            Matricula.objects.values("curso__nome")
            .annotate(total=Count("id"))
            .order_by("curso__nome")
        )
        return Response({linha["curso__nome"]: linha["total"] for linha in dados})

    @action(detail=False, methods=["get"], url_path="financeiro")
    def financeiro(self, request):
        # SQL bruto para JOIN + agregação
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT a.id, a.nome, SUM(CASE WHEN m.status = %s THEN c.valor_inscricao ELSE 0 END) AS total_devido,
                       SUM(CASE WHEN m.status = %s THEN c.valor_inscricao ELSE 0 END) AS total_pago,
                       COUNT(m.id) AS matriculas
                FROM core_aluno a
                LEFT JOIN core_matricula m ON m.aluno_id = a.id
                LEFT JOIN core_curso c ON m.curso_id = c.id
                GROUP BY a.id, a.nome
                ORDER BY a.nome
                """,
                [Matricula.PENDENTE, Matricula.PAGO],
            )
            linhas = cursor.fetchall()
        return Response(
            [
                {
                    "aluno_id": r[0],
                    "nome": r[1],
                    "total_devido": float(r[2] or 0),
                    "total_pago": float(r[3] or 0),
                    "matriculas": r[4],
                }
                for r in linhas
            ]
        )
