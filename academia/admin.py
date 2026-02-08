from django.contrib import admin
from .models import Idioma, Nivel, Curso, Leccion, Lesson, Exercise, LessonProgress

admin.site.register(Idioma)
admin.site.register(Nivel)
admin.site.register(Curso)
admin.site.register(Leccion)
admin.site.register(Lesson)
admin.site.register(Exercise)
admin.site.register(LessonProgress)
