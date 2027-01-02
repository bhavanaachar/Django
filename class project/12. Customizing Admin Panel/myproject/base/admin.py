from django.contrib import admin
from .models import Devices

@admin.register(Devices)
class DevicesAdmin(admin.ModelAdmin):
    list_display = ['name', 'price']
    search_fields = ['name']
    list_filter = ['price']
    list_per_page = 10
    ordering = ['name']
    list_display_links = ['name']
    list_editable = ['price']
