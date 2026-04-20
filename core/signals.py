from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.exceptions import ValidationError
from .models import HistoricoMovimentacao, Estoque

@receiver(post_save, sender=HistoricoMovimentacao)
def atualizar_estoque(sender, instance, created, **kwargs):
    if created:
        # Busca ou cria o registro de estoque
        estoque, _ = Estoque.objects.get_or_create(
            produto=instance.produto,
            localizacao=instance.localizacao
        )

        if instance.tipo == 1: # Entrada
            estoque.quantidade += instance.quantidade
            
        elif instance.tipo == 2: # Saída
            # --- VALIDAÇÃO DE SAÍDA ---
            if estoque.quantidade < instance.quantidade:
                # Opcional: Você pode deletar a movimentação inválida se quiser
                # instance.delete() 
                raise ValidationError(
                    f"Saldo insuficiente na localização {instance.localizacao}! "
                    f"Disponível: {estoque.quantidade}, Tentativa: {instance.quantidade}"
                )
            estoque.quantidade -= instance.quantidade
            
        elif instance.tipo == 3: # Ajuste
            estoque.quantidade = instance.quantidade
        
        estoque.save()