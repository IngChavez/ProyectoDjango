"""
URL configuration for prueba project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from inicio import views
from django.conf import settings
from registros import views as views_registros

urlpatterns = [
    path('admin/', admin.site.urls),
   path('',views_registros.registros, name="Principal"),
    path('ejemplo/',views.ejemplo,name="Ejemplo"),
    path('formulario/',views.formulario,name="Formulario"),
    path('registrar/',views_registros.registrar,name="Registrar"),
    path('contacto/',views_registros.contacto,name="Contacto"),
    path('consultaContacto/',views_registros.consultaContacto,name="ConsultaContacto"),
    path('eliminarComentario/<int:id>/',views_registros.eliminarComentarioContacto,name='Eliminar'),
    path('editarComentario/<int:id>/',views_registros.editarComentarioContacto,name='Editar'), 
    path('editarComentario/<int:id>/',views_registros.consultarComentarioIndividual,name='ConsultaIndividual'),
    path('consultas/',views_registros.consultas,name="Consultas"),
    path('consulta1/',views_registros.consulta1,name="Consulta1"),
    path('consulta2/',views_registros.consulta2,name="Consulta2"),
    path('consulta3/',views_registros.consulta3,name="Consulta3"),
    path('consultas5/',views_registros.consultar5,name="Consulta5"),
    path('consultas6/',views_registros.consultar6,name="Consulta6"),
    path('consultas7/',views_registros.consultar7,name="Consulta7"),
    path('consultasSQL',views_registros.consultasSQL,name="sql"),
    path('consultas8/',views_registros.consultar8,name="Consulta8"),
    path('consultas9/',views_registros.consultar9,name="Consulta9"),
    path('consultaContactoFechas/', views_registros.consultaContactoFechas, name="ConsultaContactoFechas"),
    path('consultaContactoRegex/', views_registros.consultaContactoRegex, name="ConsultaContactoRegex"),
    path('consultaContactoUsuario/', views_registros.consultaContactoUsuario, name="ConsultaContactoUsuario"),
    path('consultaContactoTerminaEn/', views_registros.consultaContactoTerminaEn, name="ConsultaContactoTerminaEn"),
    path('consultaContactoExcluirUsuario/', views_registros.consultaContactoExcluirUsuario, name="ConsultaContactoExcluirUsuario"),
    path('consultaContactoFechasSQL/', views_registros.consultaContactoFechasSQL, name="ConsultaContactoFechasSQL"),
    path('consultaContactoRegexSQL/', views_registros.consultaContactoRegexSQL, name="ConsultaContactoRegexSQL"),
    path('consultaContactoUsuarioSQL/', views_registros.consultaContactoUsuarioSQL, name="ConsultaContactoUsuarioSQL"),
    path('consultaContactoTerminaEnSQL/', views_registros.consultaContactoTerminaEnSQL, name="ConsultaContactoTerminaEnSQL"),
    path('consultaContactoExcluirUsuarioSQL/', views_registros.consultaContactoExcluirUsuarioSQL, name="ConsultaContactoExcluirUsuarioSQL"),
    path('subir', views_registros.archivos, name='Subir'),
]   


if settings.DEBUG:
    from django.conf.urls.static import static
    urlpatterns += static (settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
