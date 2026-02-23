from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def home_view(request):
    
    return HttpResponse("this is a home page")

def add_view(request):
    n1=20
    n2=40
    res=n1+n2
    
    return HttpResponse(f'the sum is {res}')


def addtwo_view(request, n1, n2):
    
    res=n1+n2
    
    return HttpResponse(f'Addition of {n1} and{n2} is:{res}')
    
    
    
def mult_view(request):
    data1=int(request.GET.get('a'))
    data2=int(request.GET.get('b'))
    
    return HttpResponse(f'multiplication of {data1}and {data2}={data1*data2}')