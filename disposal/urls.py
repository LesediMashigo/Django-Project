from django.urls import path
from . import views

urlpatterns = [
    path('map/', views.map_view, name='disposal_map'),
    path('recyclers/', views.recyclers_list, name='recyclers_list'),
]