from django.shortcuts import render, redirect
from . models import *
from django.http import HttpResponse, HttpResponseRedirect


def home(request):
    return render(request,'home.html',)
