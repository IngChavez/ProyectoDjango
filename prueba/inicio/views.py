from django.shortcuts import render, HttpResponse


# Create your views here.

def principal(request):
    return render(request,"inicio/principal.html")

def ejemplo(request):
    tarjeta="<h1>Hola Emiliano</h1>"
    return HttpResponse(menu+tarjeta)

def contacto(request):
   return render(request,"inicio/contacto.html")

def formulario(request):
    return render(request,"inicio/formulario.html")

def ejemplo(request):
   return render(request,"inicio/ejemplo.html")
