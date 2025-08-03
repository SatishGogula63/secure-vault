from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_key, name='add_key'),
    path('decrypt/<int:pk>/', views.decrypt_key, name='decrypt_key'),
    path('delete/<int:pk>/', views.delete_key, name='delete_key'),
]
