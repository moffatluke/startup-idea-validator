from django.urls import path
from . import views

urlpatterns = [
    path('', views.form_view, name='form'),
    path('save/', views.save_view, name='save'),
]