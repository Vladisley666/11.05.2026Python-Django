from django.urls import path
from . import views

urlpatterns = [
    path('', views.restaurant_list, name='restaurant_list'),
    path('add/', views.restaurant_add, name='restaurant_add'),
    path('edit/<int:pk>/', views.restaurant_edit, name='restaurant_edit'),
    path('delete/<int:pk>/', views.restaurant_delete, name='restaurant_delete'),
]