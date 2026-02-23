
from django.contrib import admin,path
from .import views


urlpatterns = [
    path('profile/',views.profile,name="profile"),
    path('services/',views.services,name="services")
]
