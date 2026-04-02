from django.contrib import admin
from .models import Report

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ['reference_number', 'area', 'category', 'status', 'created_at']
    list_filter = ['status', 'area', 'category']
    search_fields = ['reference_number', 'location_description']
