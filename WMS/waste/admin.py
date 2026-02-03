from django.contrib import admin

# Register your models here.
from .models import Waste, CollectedWaste, BatchStudent 
admin.site.register(Waste)
admin.site.register(CollectedWaste)
admin.site.register(BatchStudent)
