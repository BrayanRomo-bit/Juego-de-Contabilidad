from django.shortcuts import render

from django.shortcuts import render, get_object_or_404
from .models import Nivel

def menu_principal(request):
    niveles = Nivel.objects.all().order_by('numero')
    return render(request, 'niveles/menu.html', {'niveles': niveles})

def jugar_nivel(request, numero_nivel):
    nivel_actual = get_object_or_404(Nivel, numero=numero_nivel)
    
    if nivel_actual.tipo_mecanica == 'cascada':
        preguntas = nivel_actual.preguntas.all().order_by('orden')
    else:
        preguntas = nivel_actual.preguntas.all()

    contexto = {
        'nivel': nivel_actual,
        'preguntas': preguntas 
    }
    
    return render(request, 'niveles/nivel_base.html', contexto)