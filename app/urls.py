from django.urls import path
from . import views
from django.contrib import admin
from django.db import models
from django.contrib.auth.models import User


urlpatterns = [
    path('',views.home,name = 'home'),
    path('home',views.home,name = 'home'),

]