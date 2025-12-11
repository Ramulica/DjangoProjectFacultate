from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("info/", views.info, name="info"),
    path("log", views.log_view, name="log"),
    path("menu/", views.menu_view, name="menu"),
    path("drink/<int:pk>/", views.drink_detail, name="drink_detail"),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("profile/", views.profile_view, name="profile"),
    path("confirma_mail/<str:cod>/", views.confirma_email, name="confirma_email"),

]
