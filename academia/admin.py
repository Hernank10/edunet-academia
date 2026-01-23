from django.contrib import admin
from .models import Idioma, Nivel, Curso


@admin.register(Idioma)
class IdiomaAdmin(admin.ModelAdmin):
    search_fields = ("nombre",)


@admin.register(Nivel)
class NivelAdmin(admin.ModelAdmin):
    list_display = ("codigo", "orden")
    ordering = ("orden",)


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "nivel", "activo")
    list_filter = ("nivel", "activo")
    prepopulated_fields = {"slug": ("titulo",)}
    search_fields = ("titulo",)

from .models import Leccion


@admin.register(Leccion)
class LeccionAdmin(admin.ModelAdmin):
    list_display = ("titulo", "curso", "orden", "activa")
    list_filter = ("curso", "activa")
    ordering = ("curso", "orden")
    prepopulated_fields = {"slug": ("titulo",)}


