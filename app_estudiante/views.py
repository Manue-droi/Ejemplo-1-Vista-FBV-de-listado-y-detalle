from django.shortcuts import render, redirect
from .models import Estudiante

def estudiantes_view(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        edad = request.POST.get("edad")
        if nombre and edad:
            Estudiante.objects.create(nombre=nombre, edad=int(edad))
            return redirect("estudiante_request")

    estudiantes = Estudiante.objects.all()
    return render(request, "app_estudiante/estudiantes.html", {"estudiantes": estudiantes})
