from django.urls import path
from . import views

urlpatterns = [
    path('', views.form_view, name='form'),
    path('save/', views.save_view, name='save'),
    path('history/', views.history_view, name='history'),
    path('history/<int:pk>/', views.history_detail_view, name='history_detail'),
]