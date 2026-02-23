from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def hydjobsinfo(request):
    s='<h1>hydbard nojjjj indfodjihhcnnrtyuiijhcxfghjhgxfghjcghhtyujhttghgfc</h1>'
    return HttpResponse(s)

def punejobsinfo(request):
    s='<h1>pune nojjjj indfodjihhcnnc</h1>'
    return HttpResponse(s)

def mumjobsinfo(request):
    s='<h1>mumbai nojjjj indfodjihhcnnc</h1>'
    return HttpResponse(s)

def kholapurjobsinfo(request):
    s='<h1>pkhopulat nojjjj indfodjihhcnnc</h1>'
    return HttpResponse(s)