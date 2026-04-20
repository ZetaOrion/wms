from django.db import models
from django.contrib.auth.models import User

# --- PRODUTO ---
class Produto(models.Model):
    sku = models.IntegerField(primary_key=True)
    descricao = models.TextField(blank=True, null=True)
    categoria = models.CharField(max_length=100)
    codigo_barras = models.BigIntegerField()

    def __str__(self):
        # REMOVA o "self.nome" daqui. Use a descrição ou o SKU:
        return f"{self.sku} - {self.descricao[:20]}" # Mostra o SKU e os primeiros 20 caracteres da descrição

# --- WAREHOUSE / LOCALIZAÇÃO ---
class Localizacao(models.Model):
    TIPOS_LOCAL = [
        ('porta-palete', 'Porta-Palete'),
        ('drive-in', 'Drive-in'),
        ('estanteria', 'Estanteria'),
    ]
    id_localizacao = models.CharField(max_length=50, primary_key=True)
    rua = models.IntegerField()
    modulo = models.CharField(max_length=10)
    nivel = models.CharField(max_length=10)
    posicao = models.IntegerField()
    tipo = models.CharField(max_length=50, choices=TIPOS_LOCAL)

    def __str__(self):
        return self.id_localizacao

# --- ESTOQUE (Tabela Associativa Produto x Localização) ---
class Estoque(models.Model):
    id_estoque = models.AutoField(primary_key=True)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    localizacao = models.ForeignKey(Localizacao, on_delete=models.CASCADE)
    quantidade = models.IntegerField(default=0)

    class Meta:
        verbose_name_plural = "Estoque"
        unique_together = ('produto', 'localizacao')

# --- PEDIDOS ---
class Pedido(models.Model):
    id_pedido = models.IntegerField(primary_key=True)
    data_pedido = models.DateField()
    id_faturamento = models.IntegerField()
    # Relacionamento N:N com Produto através da tabela associativa ProdutosPedidos
    produtos = models.ManyToManyField(Produto, through='ProdutosPedidos')

    def __str__(self):
        return f"Pedido {self.id_pedido}"

# --- PRODUTOS_PEDIDOS (Associativa Pedido x Produto) ---
class ProdutosPedidos(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade_pedida = models.IntegerField(default=1) # Adicionei para fazer sentido prático
    data_pedido = models.DateField()
    descricao = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name_plural = "Produtos nos Pedidos"

# --- HISTÓRICO_MOVIMENTACOES ---
class HistoricoMovimentacao(models.Model):
    TIPOS_MOV = [
        (1, 'Entrada'),
        (2, 'Saída'),
        (3, 'Ajuste'),
    ]
    id_movimentacao = models.AutoField(primary_key=True)
    tipo = models.IntegerField(choices=TIPOS_MOV)
    quantidade = models.IntegerField()
    data = models.DateField(auto_now_add=True)
    # Usando o usuário padrão do Django para rastrear quem fez a ação
    usuario = models.ForeignKey(User, on_delete=models.PROTECT) 
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    localizacao = models.ForeignKey(Localizacao, on_delete=models.CASCADE)
    # Chave estrangeira para Pedido (opcional, caso seja uma saída de venda)
    pedido = models.ForeignKey(Pedido, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        verbose_name_plural = "Histórico de Movimentações"