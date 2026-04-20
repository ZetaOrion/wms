from django.shortcuts import render, redirect, get_object_or_404 # Corrigido aqui
from .models import Produto, Estoque
from .forms import ProdutoForm

# Suas views que já funcionam
def dashboard_estoque(request):
    itens = Estoque.objects.select_related('produto', 'localizacao').all()
    context = {
        'itens': itens,
        'total_produtos': Produto.objects.count(),
        'pecas_totais': sum(item.quantidade for item in itens),
        'vagas_ocupadas': itens.count(),
    }
    return render(request, 'core/estoque.html', context)

def catalogo_produtos(request):
    produtos = Produto.objects.all()
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('catalogo_produtos')
    else:
        form = ProdutoForm()
    return render(request, 'core/catalogo.html', {'produtos': produtos, 'form': form})

# --- NOVAS VIEWS PARA O CRUD COMPLETO ---

# UPDATE: Editar Produto
def editar_produto(request, sku):
    produto = get_object_or_404(Produto, sku=sku)
    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)
        if form.is_valid():
            form.save()
            return redirect('catalogo_produtos')
    else:
        form = ProdutoForm(instance=produto)
    return render(request, 'core/editar_produto.html', {'form': form, 'produto': produto})

# DELETE: Excluir Produto
def excluir_produto(request, sku):
    produto = get_object_or_404(Produto, sku=sku)
    if request.method == 'POST':
        produto.delete()
        return redirect('catalogo_produtos')
    return render(request, 'core/confirmar_exclusao.html', {'produto': produto})