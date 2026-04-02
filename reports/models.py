from django.db import models
from django.contrib.auth.models import User
import random

class Report(models.Model):
    CATEGORY_CHOICES = [
        ('household', 'Household Waste'),
        ('spaza', 'Spaza Shop Waste'),
        ('bulk', 'Bulk / Furniture'),
        ('hazardous', 'Hazardous Waste'),
        ('garden', 'Garden Waste'),
    ]
    
    STATUS_CHOICES = [
        ('received', 'Report Received'),
        ('assigned', 'Assigned to Sol Plaatje Municipality'),
        ('scheduled', 'Cleanup Scheduled'),
        ('completed', 'Cleanup Completed'),
        ('rejected', 'Cannot Action'),
    ]
    
    AREA_CHOICES = [
        ('galeshewe', 'Galeshewe'),
        ('roodepan', 'Roodepan'),
        ('greenpoint', 'Greenpoint'),
        ('other', 'Other Kimberley Area'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    is_anonymous = models.BooleanField(default=False)
    photo = models.ImageField(upload_to='reports/')
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    area = models.CharField(max_length=20, choices=AREA_CHOICES, default='galeshewe')
    location_description = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='received')
    reference_number = models.CharField(max_length=10, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    scheduled_date = models.DateField(null=True, blank=True)
    completed_date = models.DateField(null=True, blank=True)
    rejection_reason = models.TextField(blank=True, null=True)
    after_photo = models.ImageField(upload_to='reports/after/', null=True, blank=True)
    
    def __str__(self):
        return f"{self.reference_number} - {self.area} - {self.get_status_display()}"
    
    def save(self, *args, **kwargs):
        if not self.reference_number:
            self.reference_number = f"KIM{random.randint(10000, 99999)}"
        super().save(*args, **kwargs)