

# Create your views here.

from django.shortcuts import render
from django.http import HttpResponse


def home_view(request):
    
    return HttpResponse("<h1 style='color: red'>welcome to batch 1278</h1>")

def about_view(request):
    return HttpResponse( "op")

def contact_view(request):
    return HttpResponse("456789")

def addtwoview_view(request):
    return HttpResponse("java by kiran")

def see_view(request):
    return HttpResponse("see the website ")