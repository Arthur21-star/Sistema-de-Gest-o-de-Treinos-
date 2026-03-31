from django.db import models

class Treino(models.Model):

    TIPO_CHOICES = [
        ('CARDIO', 'cardio'),
        ('FORÇA', 'força'),
        ('ALONGAMENTO', 'alongamento'),
    ]

    STATUS_CHOICES = [
        ('PENDENTE', 'pendente'),
        ('CONCLUIDO', 'concluido'),
    ]

    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    duracao = models.IntegerField()  # minutos
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    def __str__(self):
        return self.nome

