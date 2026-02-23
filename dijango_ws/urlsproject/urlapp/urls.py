from django.urls import path
from urlapp import views 

urlpatterns = [
   
    path('hjob/',views.hydjobsinfo),
    path('punhjob/',views.punejobsinfo),
    path('mumhjob/',views.mumjobsinfo),
    path('khojob/',views.kholapurjobsinfo),
    

]
