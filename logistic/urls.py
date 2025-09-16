from django.urls import path
from . import views

urlpatterns = [
    path('logistic/', views.logistic, name='logistic'),
]