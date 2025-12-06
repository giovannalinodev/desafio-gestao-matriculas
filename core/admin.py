from django.contrib import admin

from .models import Aluno, Curso, Matricula


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ("nome", "email", "cpf", "data_ingresso")
    search_fields = ("nome", "email", "cpf")


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("nome", "carga_horaria", "valor_inscricao", "status")
    list_filter = ("status",)
    search_fields = ("nome",)


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ("aluno", "curso", "status", "data_matricula")
    list_filter = ("status",)
    autocomplete_fields = ("aluno", "curso")
