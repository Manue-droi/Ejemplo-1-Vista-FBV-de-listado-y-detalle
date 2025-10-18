from django.urls import path
from . import views

urlpatterns = [
    path("estudiante/", views.estudiantes_view, name="estudiante_request"),
]
