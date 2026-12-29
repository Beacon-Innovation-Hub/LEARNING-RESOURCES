from django.contrib.auth import views as auth_views
from django.urls import include, path
from cases.views import portal, TokenView

urlpatterns = [
    path("accounts/login/", auth_views.LoginView.as_view(), name="login"),
    path("accounts/logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("portal/", portal, name="portal"),
    path("api/token/", TokenView.as_view(), name="token"),
    path("api/v1/", include("cases.urls")),
]
