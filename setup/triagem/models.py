from django.db import models

class SintomaOpcao(models.Model):
    nome = models.CharField(max_length=100)
    especialidade_sugerida = models.CharField(max_length=100)
    orientacao = models.TextField()
    
    def __str__(self):
        return self.nome

class MensagemTriagem(models.Model):
    remetente = models.CharField(max_length=20)
    texto = models.TextField()
    especialidade_indicada = models.CharField( max_length=100, blank=True, null=True)
    criado_em = models.DateTimeField( auto_now_add=True)
    
    def __str__(self):
        return f"{self.remetente}: {self.texto[:30]}"
    