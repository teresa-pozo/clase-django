from django.shortcuts import render

# Create your views here.
def presentacion(request):
    return render(request, 'base.html')

from django.http import HttpResponse

def inicio(request):
    return HttpResponse("<h1>Tere Dev</h1><p>Bienvenido a mi landing page</p>")