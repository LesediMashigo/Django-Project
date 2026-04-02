from django.shortcuts import render
from .models import DisposalSite
import json

def map_view(request):
    """Display map of disposal sites"""
    sites = DisposalSite.objects.all()
    
    # Create markers for map
    markers = []
    for site in sites:
        markers.append({
            'lat': float(site.latitude),
            'lng': float(site.longitude),
            'name': site.name,
            'type': site.get_site_type_display(),
            'address': site.address,
            'phone': site.phone,
            'hours': site.hours,
            'accepts': site.accepts,
        })
    
    return render(request, 'disposal/map.html', {
        'sites': sites,
        'markers': json.dumps(markers)
    })

def recyclers_list(request):
    """List of recyclers"""
    recyclers = DisposalSite.objects.filter(site_type='recycler')
    return render(request, 'disposal/recyclers.html', {'recyclers': recyclers})