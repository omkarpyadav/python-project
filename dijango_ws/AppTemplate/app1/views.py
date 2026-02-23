from django.shortcuts import render

# Create your views here.
def profile(request):
    return render(request,'profile.html')

def service(request):
    return render(request,'service.html')