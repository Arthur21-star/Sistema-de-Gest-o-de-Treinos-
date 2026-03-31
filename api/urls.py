from django.urls import path
from . import views  

urlpatterns = [
    path('treinos/', views.listar_treinos),
    path('treinos/cardio/', views.treinos_cardio),
]