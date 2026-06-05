from django.contrib import admin
from .models import Analysis
# import the model from this app's models.py

admin.site.register(Analysis) 
# tell the admin panel to manage it