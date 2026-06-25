from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CourseForm
from .models import Course


def home_view(request):
    return render(request, "courses/home.html")


@login_required
def course_list_view(request):
    courses = Course.objects.select_related("created_by").all()
    return render(request, "courses/course_list.html", {"courses": courses})


@permission_required("courses.add_course", raise_exception=True)
def course_create_view(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save(commit=False)
            course.created_by = request.user
            course.save()
            messages.success(request, "Course muvaffaqiyatli yaratildi.")
            return redirect("course_list")
    else:
        form = CourseForm()
    return render(request, "courses/course_form.html", {"form": form})


@permission_required("courses.change_course", raise_exception=True)
def course_update_view(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, "Course yangilandi.")
            return redirect("course_list")
    else:
        form = CourseForm(instance=course)
    return render(request, "courses/course_form.html", {"form": form, "course": course})


@permission_required("courses.delete_course", raise_exception=True)
def course_delete_view(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        course.delete()
        messages.success(request, "Course o'chirildi.")
        return redirect("course_list")
    return render(request, "courses/course_confirm_delete.html", {"course": course})


@login_required
def course_enroll_view(request, pk):
    course = get_object_or_404(Course, pk=pk)
    course.students.add(request.user)
    messages.success(request, f"Siz '{course.title}' courseiga yozildingiz.")
    return redirect("course_list")
