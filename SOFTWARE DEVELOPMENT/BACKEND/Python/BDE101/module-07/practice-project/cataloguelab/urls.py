from django.urls import path

from catalogue import views

urlpatterns = [
    path("api/v1/catalogue/baseline/", views.baseline),
    path("api/v1/catalogue/", views.optimized),
    path("api/v1/catalogue/cached/", views.cached),
]
