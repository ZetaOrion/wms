from django.contrib import admin
from .models import Produto, Localizacao, Estoque, Pedido, ProdutosPedidos, HistoricoMovimentacao


# Permite editar os produtos dentro da tela do pedido (Inline)
class ProdutosPedidosInline(admin.TabularInline):
    model = ProdutosPedidos
    extra = 1

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id_pedido', 'data_pedido', 'id_faturamento')
    inlines = [ProdutosPedidosInline]

@admin.register(HistoricoMovimentacao)
class HistoricoMovimentacaoAdmin(admin.ModelAdmin):
    list_display = ('id_movimentacao', 'tipo', 'produto', 'quantidade', 'data', 'usuario')
    list_filter = ('tipo', 'data')

# Mantemos os anteriores
admin.site.register(Produto)
admin.site.register(Localizacao)
admin.site.register(Estoque)