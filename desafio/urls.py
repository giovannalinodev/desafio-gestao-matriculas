from django.contrib import admin
from django.urls import include, path
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions

from core import views as core_views
from core.api.router import router as api_router

schema_view = get_schema_view(
    openapi.Info(
        title="Desafio Dev API",
        default_version="v1",
        description="Documentação da API de alunos, cursos e matrículas",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", core_views.painel, name="painel"),
    path("alunos/<int:aluno_id>/", core_views.historico_aluno, name="historico_aluno"),
    path("financeiro/", core_views.relatorio_financeiro, name="relatorio_financeiro"),
    path("api/", include(api_router.urls)),
    path("api/relatorios/financeiro/", core_views.api_relatorio_financeiro, name="api_relatorio_financeiro"),
    path("api/docs/", schema_view.with_ui("swagger", cache_timeout=0), name="api_docs"),
]
