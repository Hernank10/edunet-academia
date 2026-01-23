from django.shortcuts import get_object_or_404, render
from django.http import HttpResponseForbidden
from progreso.utils import leccion_disponible

from django.shortcuts import render
from .models import Curso
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Curso, Leccion
from progreso.models import ProgresoLeccion


def dashboard(request):
    cursos = Curso.objects.select_related("nivel", "idioma")
    return render(request, "academia/dashboard.html", {
        "cursos": cursos
    })

def leccion_detail(request, slug):
    leccion = get_object_or_404(Leccion, slug=slug)

    if not leccion_disponible(request.user, leccion):
        return HttpResponseForbidden(
            "Esta lección está bloqueada. Completa la anterior."
        )

    return render(request, "academia/leccion_detail.html", {
        "leccion": leccion
    })

from django.contrib.auth.decorators import login_required
from .models import Curso
from progreso.models import ProgresoLeccion
from progreso.utils import leccion_disponible


@login_required
def dashboard_estudiante(request):
    usuario = request.user

    cursos = Curso.objects.filter(activo=True).select_related("nivel")

    data = []

    for curso in cursos:
        lecciones = curso.lecciones.all()
        total = lecciones.count()
        completadas = ProgresoLeccion.objects.filter(
            usuario=usuario,
            leccion__curso=curso,
            completada=True
        ).count()

        progreso = int((completadas / total) * 100) if total > 0 else 0

        lecciones_data = []
        for leccion in lecciones:
            lecciones_data.append({
                "obj": leccion,
                "disponible": leccion_disponible(usuario, leccion),
                "completada": ProgresoLeccion.objects.filter(
                    usuario=usuario,
                    leccion=leccion,
                    completada=True
                ).exists()
            })

        data.append({
            "curso": curso,
            "nivel": curso.nivel,
            "progreso": progreso,
            "lecciones": lecciones_data
        })

    return render(request, "academia/dashboard.html", {
        "data": data
    })

from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from progreso.models import ProgresoLeccion
from .models import Curso


@login_required
def curso_detail(request, slug):
    curso = get_object_or_404(Curso, slug=slug)
    lecciones = list(curso.lecciones.all())

    progreso = {
        p.leccion_id: p.completada
        for p in ProgresoLeccion.objects.filter(
            usuario=request.user,
            leccion__curso=curso
        )
    }

    desbloqueadas = []
    permitir = True

    for leccion in lecciones:
        completada = progreso.get(leccion.id, False)

        desbloqueadas.append({
            "obj": leccion,
            "completada": completada,
            "bloqueada": not permitir
        })

        if not completada:
            permitir = False

    return render(request, "academia/curso_detail.html", {
        "curso": curso,
        "lecciones": desbloqueadas
    })

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect

@login_required
def lesson_detail(request, slug, lesson_id):
    course = get_object_or_404(Course, slug=slug)
    lesson = get_object_or_404(
        Lesson,
        id=lesson_id,
        course=course
    )

    progress, _ = LessonProgress.objects.get_or_create(
        user=request.user,
        lesson=lesson
    )

    if request.method == "POST":
        progress.completed = True
        progress.save()
        return redirect("academia:curso_detail", slug=course.slug)

    return render(request, "academia/lesson_detail.html", {
        "course": course,
        "lesson": lesson,
        "progress": progress
    })

@login_required
def course_lessons(request, curso_id):
    curso = get_object_or_404(Curso, id=curso_id)
    lecciones = Leccion.objects.filter(curso=curso).order_by("orden")

    progreso_usuario = {
        p.leccion_id: p.completada
        for p in ProgresoLeccion.objects.filter(
            usuario=request.user,
            leccion__curso=curso
        )
    }

    lecciones_con_estado = []
    desbloqueada = True

    for leccion in lecciones:
        completada = progreso_usuario.get(leccion.id, False)

        lecciones_con_estado.append({
            "leccion": leccion,
            "completada": completada,
            "desbloqueada": desbloqueada
        })

        if not completada:
            desbloqueada = False

    return render(
        request,
        "academia/course_lessons.html",
        {
            "curso": curso,
            "lecciones": lecciones_con_estado
        }
    )

