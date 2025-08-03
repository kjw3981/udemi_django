from django.urls import path
from . import views

app_name = 'temp'

urlpatterns = [
    path('index/', views.index, name='index'),
    path('home/', views.home, name='home'),
    path('sample/', views.sample, name='sample'),
]    

