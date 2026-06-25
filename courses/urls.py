from django.urls import path

from . import views

urlpatterns = [
    path("", views.course_list_view, name="course_list"),
    path("create/", views.course_create_view, name="course_create"),
    path("<int:pk>/edit/", views.course_update_view, name="course_update"),
    path("<int:pk>/delete/", views.course_delete_view, name="course_delete"),
    path("<int:pk>/enroll/", views.course_enroll_view, name="course_enroll"),
]
