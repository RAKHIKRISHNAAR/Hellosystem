from django.contrib import admin
from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now
from datetime import timedelta

class Registration(models.Model):
    First_name = models.CharField(max_length=200, blank=True, null=True)
