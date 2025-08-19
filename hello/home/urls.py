from django.contrib import admin
from django.urls import path
from home import views

urlpatterns = [
    path("", views.home, name="home"),
    path("home/", views.home, name="home"),
    path("index/", views.index, name="index"),
    path("services/", views.services, name="services"),
    path("contact/", views.contact, name="contact"),
    path("about/", views.about, name="about"),
    path("area/", views.square_area, name="square_area"),
    #path("nomura/", views.nomura, name="nomura"),
    path("login/", views.user, name="user"),
    path('user_logout/', views.user_logout, name='user_logout')
]
