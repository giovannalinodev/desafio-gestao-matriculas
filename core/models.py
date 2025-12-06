from django.db import models
from django.utils import timezone


class Aluno(models.Model):
    nome = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    cpf = models.CharField(max_length=14, unique=True)
    data_ingresso = models.DateField(default=timezone.now)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Curso(models.Model):
    ATIVO = "ativo"
    INATIVO = "inativo"
    STATUS_OPCOES = [(ATIVO, "Ativo"), (INATIVO, "Inativo")]

    nome = models.CharField(max_length=255)
    carga_horaria = models.PositiveIntegerField()
    valor_inscricao = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_OPCOES, default=ATIVO)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Matricula(models.Model):
    PAGO = "pago"
    PENDENTE = "pendente"
    STATUS_OPCOES = [(PAGO, "Pago"), (PENDENTE, "Pendente")]

    aluno = models.ForeignKey(Aluno, related_name="matriculas", on_delete=models.CASCADE)
    curso = models.ForeignKey(Curso, related_name="matriculas", on_delete=models.CASCADE)
    data_matricula = models.DateField(default=timezone.now)
    status = models.CharField(max_length=10, choices=STATUS_OPCOES, default=PENDENTE)

    class Meta:
        unique_together = ("aluno", "curso")
        ordering = ["-data_matricula"]

    def __str__(self):
        return f"{self.aluno} - {self.curso}"

    @property
    def valor_devido(self):
        return self.curso.valor_inscricao if self.status == self.PENDENTE else 0
