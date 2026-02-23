from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def hydjobs(request):
    s='hyderabd jobs information ok'
    return HttpResponse(s)

def punejobs(request):
    s='pune jobs are beratidiul information ok'
    return HttpResponse(s)

def mumbaijobs(request):
    s='<h2>mumbaijobs chy aai che gand jobs information ok</h2>'
    return HttpResponse(s)

def parbhanijobs(request):
    s='<h1>parbhani jobs information ok</h1>'
    return HttpResponse(s)