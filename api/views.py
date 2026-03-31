from django.shortcuts import render
from django.http import HttpResponse

def listar_treinos(request):
    return HttpResponse("Lista de treinos")

def treinos_cardio(request):
    return HttpResponse("Treinos de cardio")