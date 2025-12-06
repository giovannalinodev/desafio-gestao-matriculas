from django.core.management.base import BaseCommand

from core.models import Aluno, Curso, Matricula


class Command(BaseCommand):
    help = "Cria dados de demonstração (alunos, cursos e matrículas)."

    def handle(self, *args, **options):
        alunos = [
            ("Ana Silva", "ana@teste.com", "111.111.111-11"),
            ("Bruno Souza", "bruno@teste.com", "222.222.222-22"),
            ("Carla Lima", "carla@teste.com", "333.333.333-33"),
        ]

        cursos = [
            ("Python Básico", 40, 500.00),
            ("Django Web", 60, 800.00),
            ("APIs com DRF", 30, 600.00),
        ]

        alunos_objs = []
        for nome, email, cpf in alunos:
            obj, _ = Aluno.objects.get_or_create(nome=nome, email=email, cpf=cpf)
            alunos_objs.append(obj)

        cursos_objs = []
        for nome, carga, valor in cursos:
            obj, _ = Curso.objects.get_or_create(
                nome=nome, defaults={"carga_horaria": carga, "valor_inscricao": valor}
            )
            cursos_objs.append(obj)

        # Criar matrículas de demonstração
        combinacoes = [
            (0, 0, Matricula.PAGO),
            (0, 1, Matricula.PENDENTE),
            (1, 1, Matricula.PAGO),
            (2, 2, Matricula.PENDENTE),
        ]

        criadas = 0
        for aluno_idx, curso_idx, status in combinacoes:
            aluno = alunos_objs[aluno_idx]
            curso = cursos_objs[curso_idx]
            matricula, created = Matricula.objects.get_or_create(
                aluno=aluno,
                curso=curso,
                defaults={"status": status},
            )
            if created:
                criadas += 1

        self.stdout.write(
            self.style.SUCCESS(f"Seed concluído. Matrículas criadas: {criadas}")
        )
