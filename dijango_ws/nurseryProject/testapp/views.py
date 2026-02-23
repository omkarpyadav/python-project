from django.shortcuts import render
import datetime
# Create your views here.
def dateinfo(request):
    date=datetime.datetime.now()
    name="omkar"
    
    my_dict={'msg':date,'guest':name}
    return render (request,'test.html',context=my_dict)