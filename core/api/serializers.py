from rest_framework import serializers

from core.models import Aluno, Curso, Matricula


class AlunoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aluno
        fields = ["id", "nome", "email", "cpf", "data_ingresso"]


class CursoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Curso
        fields = ["id", "nome", "carga_horaria", "valor_inscricao", "status"]


class MatriculaSerializer(serializers.ModelSerializer):
    aluno = AlunoSerializer(read_only=True)
    aluno_id = serializers.PrimaryKeyRelatedField(
        queryset=Aluno.objects.all(), source="aluno", write_only=True
    )
    curso = CursoSerializer(read_only=True)
    curso_id = serializers.PrimaryKeyRelatedField(
        queryset=Curso.objects.all(), source="curso", write_only=True
    )

    class Meta:
        model = Matricula
        fields = [
            "id",
            "aluno",
            "aluno_id",
            "curso",
            "curso_id",
            "data_matricula",
            "status",
            "valor_devido",
        ]
        read_only_fields = ["valor_devido"]
