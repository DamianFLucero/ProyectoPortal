from django.shortcuts import render 
from noticias.models import Articulo

def index(request): 
    return render(request, 'noticias/listar_articulo.html')


def nosotros(request):
    return render(request, 'home.html')