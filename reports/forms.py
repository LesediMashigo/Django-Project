from django import forms
from .models import Report

class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ['photo', 'area', 'location_description', 'category', 'description', 'is_anonymous', 'latitude', 'longitude']
        widgets = {
            'location_description': forms.TextInput(attrs={'placeholder': 'Street name or landmark'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Any additional details...'}),
            'latitude': forms.HiddenInput(),
            'longitude': forms.HiddenInput(),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['photo'].required = True