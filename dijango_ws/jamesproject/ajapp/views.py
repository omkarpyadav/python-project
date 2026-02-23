from django.shortcuts import render

# Create your views here.

def Hello(request):
    return render(request,'testapp/Hello1.html')