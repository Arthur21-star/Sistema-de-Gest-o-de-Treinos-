from django.db import models

class Treino(models.Model): 
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    data = models.DateField()

    class Treino(models.Model):
   
    
     def __str__(self):
        return self.nome 

   
