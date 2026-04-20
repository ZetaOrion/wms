from django.urls import path
from . import views

urlpatterns = [
    path('estoque/', views.dashboard_estoque, name='dashboard_estoque'),
    path('produtos/', views.catalogo_produtos, name='catalogo_produtos'),
    # ESTAS DUAS LINHAS SÃO NOVAS:
    path('produtos/editar/<int:sku>/', views.editar_produto, name='editar_produto'),
    path('produtos/excluir/<int:sku>/', views.excluir_produto, name='excluir_produto'),
]