from django.urls import path

from inventory import views

urlpatterns = [
    path("health/live/", views.live),
    path("health/ready/", views.ready),
    path("api/v1/items/", views.items),
]
