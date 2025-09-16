from django.urls import path
from .views import *

urlpatterns = [
    path("", PageHome, name="home"),
    path("About/", PageAbout, name="about"),
    path("Services/", PageServices, name="services"),
    path("Achievements/", PageAchievement, name="achievements"),
    path("Blog/", PageBlog, name="blog"),
    path("Contact/", PageContact, name="contact"),
]
