from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('delete/<int:id>/', views.delete_booking, name='delete_booking'),

    path('ticket/<int:id>/', views.download_ticket, name='ticket'),
]