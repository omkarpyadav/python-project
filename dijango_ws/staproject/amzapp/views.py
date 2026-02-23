from django.shortcuts import render

# Create your views here.


def home(request):
    return render(request, 'hop.html')

def index(request):
    return render(request, 'ind.html')
