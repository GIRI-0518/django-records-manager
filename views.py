from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import CourseForm, StudentForm
from .models import Course, Student


def home(request):
    return render(request, "records/home.html")


def contact(request):
    return render(request, "records/contact.html")


def student_list(request):
    query = request.GET.get("q", "").strip()
    students = Student.objects.prefetch_related("courses").order_by("id")
    if query:
        students = students.filter(name__icontains=query)
    return render(request, "records/students.html", {"students": students, "query": query})


def student_form(request, pk=None):
    student = get_object_or_404(Student, pk=pk) if pk else None
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        messages.success(request, "Student saved")
        return redirect("students")
    title = "Edit student" if student else "Add a student"
    return render(request, "records/student_form.html", {"form": form, "title": title})


@require_POST
def student_delete(request, pk):
    get_object_or_404(Student, pk=pk).delete()
    messages.success(request, "Student removed")
    return redirect("students")


def course_list(request):
    form = CourseForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Course added")
        return redirect("courses")
    courses = Course.objects.prefetch_related("students").order_by("id")
    return render(request, "records/courses.html", {"courses": courses, "form": form})
