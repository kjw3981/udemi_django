from django.urls import path
from . import views

app_name = 'first'

urlpatterns = [
    path('index/', views.index, name='index'),
    path('base/', views.base, name='index'),
]    

