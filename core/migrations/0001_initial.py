from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Aluno",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nome", models.CharField(max_length=255)),
                ("email", models.EmailField(max_length=254, unique=True)),
                ("cpf", models.CharField(max_length=14, unique=True)),
                ("data_ingresso", models.DateField(default=django.utils.timezone.now)),
            ],
            options={"ordering": ["nome"]},
        ),
        migrations.CreateModel(
            name="Curso",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nome", models.CharField(max_length=255)),
                ("carga_horaria", models.PositiveIntegerField()),
                ("valor_inscricao", models.DecimalField(decimal_places=2, max_digits=10)),
                ("status", models.CharField(choices=[("ativo", "Ativo"), ("inativo", "Inativo")], default="ativo", max_length=10)),
            ],
            options={"ordering": ["nome"]},
        ),
        migrations.CreateModel(
            name="Matricula",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("data_matricula", models.DateField(default=django.utils.timezone.now)),
                ("status", models.CharField(choices=[("pago", "Pago"), ("pendente", "Pendente")], default="pendente", max_length=10)),
                (
                    "aluno",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="matriculas", to="core.aluno"),
                ),
                (
                    "curso",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="matriculas", to="core.curso"),
                ),
            ],
            options={"ordering": ["-data_matricula"]},
        ),
        migrations.AlterUniqueTogether(name="matricula", unique_together={("aluno", "curso")}),
    ]
