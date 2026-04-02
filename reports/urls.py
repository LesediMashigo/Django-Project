from django.urls import path
from . import views

urlpatterns = [
    path('report/new/', views.report_issue, name='report_issue'),
    path('report/my/', views.my_reports, name='my_reports'),
    path('report/<int:report_id>/', views.report_detail, name='report_detail'),
    path('profile/', views.profile, name='profile'),
]