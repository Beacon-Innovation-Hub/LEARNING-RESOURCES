from django.urls import path
from . import views

app_name = "catalog"
urlpatterns = [
    path("health/", views.health, name="health"),
    path("courses/", views.course_list, name="course_list"),
    path("courses/new/", views.course_create, name="course_create"),
    path("courses/<slug:code>/", views.course_detail, name="course_detail"),
]
