from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def static_page(request):
    return render(request, 'static.html')
