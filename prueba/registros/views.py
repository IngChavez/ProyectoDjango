import datetime
from django.http import request
from django.shortcuts import render
from .models import Alumnos, ComentarioContacto
from .forms import ComentarioContactoForm
from django.shortcuts import get_object_or_404
from .models import Archivos
from .forms import FormArchivos
from django.contrib import messages

# Create your views here.
def registros(request):
    alumnos=Alumnos.objects.all()
    return render(request,"registros/principal.html",{'alumnos':alumnos}) 

def registrar(request):
    if request.method == 'POST':
        form = ComentarioContactoForm(request.POST)
        if form.is_valid():
            form.save()
            comentarios=ComentarioContacto.objects.all()
            return render(request, 'registros/consultaContacto.html',
               {'comentarios': comentarios})
    form = ComentarioContactoForm()
    return render(request, 'registros/contacto.html', {'form': form})

def contacto(request):
    return render(request,"registros/contacto.html")

def consultaContacto(request):
    comentarios=ComentarioContacto.objects.all()
    return render(request,"registros/consultaContacto.html",{'comentarios':comentarios})


def eliminarComentarioContacto(request,id,
                               confirmacion='registros/confirmarEliminacion.html'):
    comentario=get_object_or_404(ComentarioContacto,id=id)
    if request.method=='POST':
        comentario.delete()
        comentarios=ComentarioContacto.objects.all()
        return render(request,"registros/consultaContacto.html",{'comentarios':comentarios})
    return render(request,confirmacion,{'object':comentario})


def consultarComentarioIndividual(request, id):
    comentario=ComentarioContacto.objects.get(id=id)
    return render(request,"registros/editarComentario.html",{'comentario':comentario})

def editarComentarioContacto(request, id):
    comentario=get_object_or_404(ComentarioContacto, id=id)
    form = ComentarioContactoForm(request.POST or None, instance=comentario)
    if form.is_valid():
      form.save()
      comentarios=ComentarioContacto.objects.all()
      return render(request, 'registros/consultaContacto.html', {'comentarios': comentarios})
    return render(request, 'registros/editarComentario.html', {'form': form, 'comentario': comentario})


def consultas(request):
    alumnos=Alumnos.objects.all()
    return render(request,"registros/consultas.html",{'alumnos':alumnos})

def consulta1(request):
    alumnos=Alumnos.objects.filter(carrera='TI')
    return render(request,"registros/consultas.html",{'alumnos':alumnos})

def consulta2(request):
    alumnos=Alumnos.objects.filter(carrera='TI').filter(turno='Matutino')
    return render(request,"registros/consultas.html",{'alumnos':alumnos})

def consulta3(request):
    alumnos=Alumnos.objects.all().order_by('matricula','nombre','carrera','turno','imagen')
    return render(request,"registros/consultas.html",{'alumnos':alumnos})

def consultar5(request):
   alumnos=Alumnos.objects.filter(nombre__in=["Juan", "Ana"])
   return render(request,"registros/consultas.html",{'alumnos':alumnos})    

def consultar6(request):
   fechaInicio = datetime.date(2024, 1, 1)
   fechaFin = datetime.date(2026, 12, 31)
   alumnos=Alumnos.objects.filter(created__range=(fechaInicio,fechaFin))
   return render(request,"registros/consultas.html",{'alumnos':alumnos})


def consultar7(request):
#Consultando entre modelos
   alumnos=Alumnos.objects.filter(comentario__coment__contains='No inscrito')
   return render(request,"registros/consultas.html",{'alumnos':alumnos})

def consultar8(request):
    # Trae a todos los alumnos EXCEPTO los que pertenecen a la carrera 'TI'
    alumnos = Alumnos.objects.exclude(carrera='TI')
    return render(request, "registros/consultas.html", {'alumnos': alumnos})

def consultar9(request):
    # Busca a todos los alumnos cuyo nombre empiece con la letra "A" (o "a")
    alumnos = Alumnos.objects.filter(nombre__istartswith='a')
    return render(request, "registros/consultas.html", {'alumnos': alumnos}) 


def consultasSQL(request):
   alumnos=Alumnos.objects.raw('SELECT id,matricula,nombre, carrera, turno, imagen FROM registros_alumnos WHERE carrera="TI" ORDER BY turno DESC')
   return render(request,"registros/consultas.html",{'alumnos':alumnos})   


def consultaContactoFechas(request):
    fecha_inicio = datetime.date(2026, 6, 20)
    fecha_fin = datetime.date(2026, 8, 4)
    
    # Filtra los comentarios creados entre el 20 de junio y el 4 de agosto
    comentarios = ComentarioContacto.objects.filter(created__date__range=(fecha_inicio, fecha_fin))
    return render(request, "registros/consultaContacto.html", {'comentarios': comentarios})   

def consultaContactoRegex(request):
    # Busca comentarios que contengan números o palabras específicas con expresión regular
    # Ejemplo: Busca comentarios que contengan la palabra "ayuda" o "soporte"
    comentarios = ComentarioContacto.objects.filter(mensaje__iregex=r'(ayuda|soporte)')
    return render(request, "registros/consultaContacto.html", {'comentarios': comentarios})  


def consultaContactoUsuario(request):
    # Filtra únicamente los comentarios realizados por el usuario especificado
    comentarios = ComentarioContacto.objects.filter(usuario='emi')
    return render(request, "registros/consultaContacto.html", {'comentarios': comentarios})      


def consultaContactoTerminaEn(request):
    # Trae los comentarios cuyo mensaje termine con "gracias" (ignora mayúsculas/minúsculas)
    comentarios = ComentarioContacto.objects.filter(mensaje__iendswith='gracias')
    return render(request, "registros/consultaContacto.html", {'comentarios': comentarios})

def consultaContactoExcluirUsuario(request):
    # Trae todos los comentarios EXCEPTO los creados por el usuario 'emiliano'
    comentarios = ComentarioContacto.objects.exclude(usuario='emiliano')
    return render(request, "registros/consultaContacto.html", {'comentarios': comentarios})


def consultaContactoFechasSQL(request):
    # Entre el 20 de junio y el 4 de agosto
    comentarios = ComentarioContacto.objects.raw(
        "SELECT id, usuario, mensaje, created FROM registros_comentariocontacto WHERE created BETWEEN '2026-06-20' AND '2026-08-04'"
    )
    return render(request, "registros/consultaContacto.html", {'comentarios': comentarios})

def consultaContactoRegexSQL(request):
    # Busca comentarios que contengan la expresión/palabras 'ayuda' o 'soporte'
    comentarios = ComentarioContacto.objects.raw(
        "SELECT id, usuario, mensaje, created FROM registros_comentariocontacto WHERE mensaje REGEXP '(?i)(ayuda|soporte)'"
    )
    return render(request, "registros/consultaContacto.html", {'comentarios': comentarios})

def consultaContactoUsuarioSQL(request):
    # Reemplaza 'emi' por el usuario de tus registros
    comentarios = ComentarioContacto.objects.raw(
        "SELECT id, usuario, mensaje, created FROM registros_comentariocontacto WHERE usuario = 'emi'"
    )
    return render(request, "registros/consultaContacto.html", {'comentarios': comentarios})

def consultaContactoTerminaEnSQL(request):
    # Busca mensajes que terminen con 'gracias'
    comentarios = ComentarioContacto.objects.raw(
        "SELECT id, usuario, mensaje, created FROM registros_comentariocontacto WHERE mensaje LIKE '%gracias'"
    )
    return render(request, "registros/consultaContacto.html", {'comentarios': comentarios})

def consultaContactoExcluirUsuarioSQL(request):
    # Trae todos los comentarios excepto los del usuario 'emiliano'
    comentarios = ComentarioContacto.objects.raw(
        "SELECT id, usuario, mensaje, created FROM registros_comentariocontacto WHERE usuario <> 'emiliano'"
    )
    return render(request, "registros/consultaContacto.html", {'comentarios': comentarios})   


def archivos(request):
    if request.method == 'POST':
        form = FormArchivos(request.POST, request.FILES)
        if form.is_valid():
           titulo = request.POST.get('titulo')
           descripcion = request.POST.get('descripcion')
           archivo = request.FILES.get('archivo')
           insert = Archivos(titulo=titulo, descripcion=descripcion, archivo=archivo)
           insert.save()
           return render(request, 'registros/archivos.html')
        else:
              messages.error(request, 'Error al procesar el formulario.')
    else:
        return render(request, 'registros/archivos.html', {'archivo': Archivos})