from django.contrib import admin
from .models import DisposalSite

@admin.register(DisposalSite)
class DisposalSiteAdmin(admin.ModelAdmin):
    list_display = ['name', 'site_type', 'address', 'phone']
