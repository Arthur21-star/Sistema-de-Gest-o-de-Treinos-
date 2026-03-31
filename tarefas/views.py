from django.http import JsonResponse
from .models import Treino

def listar_treinos(request):
    treinos = Treino.objects.all().values()
    return JsonResponse(list(treinos), safe=False)

def treinos_cardio(request):
    treinos = Treino.objects.filter(tipo='CARDIO').values()
    return JsonResponse(list(treinos), safe=False)
