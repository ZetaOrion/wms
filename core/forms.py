from django import forms
from .models import Produto

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['sku', 'descricao', 'categoria', 'codigo_barras']
        widgets = {
            'sku': forms.NumberInput(attrs={'class': 'form-control'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'categoria': forms.TextInput(attrs={'class': 'form-control'}),
            'codigo_barras': forms.NumberInput(attrs={'class': 'form-control'}),
        }