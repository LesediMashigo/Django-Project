from django.db import models

class DisposalSite(models.Model):
    TYPE_CHOICES = [
        ('transfer', 'Waste Transfer Station'),
        ('recycler', 'Recycling Centre'),
        ('collection', 'Collection Service'),
    ]
    
    name = models.CharField(max_length=100)
    site_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    address = models.CharField(max_length=200)
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    phone = models.CharField(max_length=20)
    hours = models.CharField(max_length=100)
    accepts = models.TextField(blank=True)
    distance = models.CharField(max_length=50, blank=True)
    
    def __str__(self):
        return self.name