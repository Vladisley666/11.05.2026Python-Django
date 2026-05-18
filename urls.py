from django.urls import path
from . import views

urlpatterns = [
    path('', views.country_list, name='country_list'),
    path('add/', views.country_add, name='country_add'),
    path('edit/<int:pk>/', views.country_edit, name='country_edit'),
    path('delete/<int:pk>/', views.country_delete, name='country_delete'),
]