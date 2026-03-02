from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('property/<uuid:i>/', views.single, name='property'),
    path('create/', views.createproperty, name='createproperty'),
    path('update/<uuid:i>/', views.updateproperty, name='updateproperty'),
    path('delete/<uuid:i>/', views.deleteproperty, name='deleteproperty'),
]
