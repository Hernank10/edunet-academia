from django.db import models
from academia.models import Leccion


class Ejercicio(models.Model):
    TIPOS = (
        ("opcion_multiple", "Opción múltiple"),
        ("completar", "Completar"),
        ("vf", "Verdadero / Falso"),
        ("ordenar", "Ordenar"),
        ("relacionar", "Relacionar"),
    )

    leccion = models.ForeignKey(
        Leccion,
        related_name="ejercicios",
        on_delete=models.CASCADE
    )

    tipo = models.CharField(max_length=30, choices=TIPOS)
    enunciado = models.TextField()

    datos = models.JSONField(
        help_text="Configuración dinámica del ejercicio"
    )

    activo = models.BooleanField(default=True)
    orden = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.leccion} — {self.tipo}"

