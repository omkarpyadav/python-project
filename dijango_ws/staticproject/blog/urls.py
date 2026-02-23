from django.urls import path
from .views import home, static_page

urlpatterns = [
    path('home/', home, name='home'),
    path('static-page/', static_page, name='static_page'),
]
