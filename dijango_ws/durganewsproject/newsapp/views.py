from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')

def homes(request):
    return render(request, 'homes.html')