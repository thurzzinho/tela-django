from django.urls import path
from . import views

urlpatterns = [
    path('', views.assistente_triagem, name='assistente_triagem'),
    path('limpar/', views.limpar_conversa, name='limpar_conversa'),
    path('inicio/', views.inicio, name='inicio'),
    path('consultas/', views.consultas, name='consultas'),
    path('perfil/', views.perfil, name='perfil'),
]
