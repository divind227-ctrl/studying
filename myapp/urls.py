from django.urls import path
from . import views

urlpatterns = [
    path('mydetails/', views.details, name='details'),
    path('cars/', views.car,name='carr'),
]
