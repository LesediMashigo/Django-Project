from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Report
from .forms import ReportForm
import json

def home(request):
    """Homepage view"""
    recent_reports = Report.objects.all().order_by('-created_at')[:5]
    stats = {
        'active': Report.objects.filter(status__in=['received', 'assigned', 'scheduled']).count(),
        'completed_this_month': Report.objects.filter(
            status='completed', 
            completed_date__month=__import__('datetime').datetime.now().month
        ).count(),
        'total': Report.objects.count(),
    }
    return render(request, 'reports/home.html', {
        'recent_reports': recent_reports,
        'stats': stats
    })

def report_issue(request):
    """Handle new dumping reports"""
    if request.method == 'POST':
        form = ReportForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save(commit=False)
            
            # Set user if logged in and not anonymous
            if request.user.is_authenticated and not report.is_anonymous:
                report.user = request.user
            else:
                report.user = None
            
            report.save()
            
            # Store report ID in session for non-authenticated users
            if not request.user.is_authenticated:
                reported_ids = request.session.get('reported_ids', [])
                reported_ids.append(report.id)
                request.session['reported_ids'] = reported_ids
            
            # Simulate WhatsApp notification
            whatsapp_message = f"KIMBERLEY CLEAN-UP: Report {report.reference_number} received. Status: {report.get_status_display()}. Track at: /reports/report/{report.id}/"
            
            messages.success(request, f'✅ Report {report.reference_number} received by Sol Plaatje Municipality! A confirmation has been sent.')
            return redirect('report_detail', report_id=report.id)
    else:
        form = ReportForm()
    
    return render(request, 'reports/report_form.html', {'form': form})

def my_reports(request):
    """Display user's reports"""
    if request.user.is_authenticated:
        reports = Report.objects.filter(user=request.user).order_by('-created_at')
    else:
        session_reports = request.session.get('reported_ids', [])
        reports = Report.objects.filter(id__in=session_reports).order_by('-created_at')
    
    return render(request, 'reports/my_reports.html', {'reports': reports})

def report_detail(request, report_id):
    """Show detailed view of a single report"""
    report = get_object_or_404(Report, id=report_id)
    
    # Check if user has permission to view this report
    if not request.user.is_authenticated and report.id not in request.session.get('reported_ids', []):
        messages.error(request, 'You do not have permission to view this report.')
        return redirect('my_reports')
    
    if request.user.is_authenticated and report.user and report.user != request.user:
        messages.error(request, 'You do not have permission to view this report.')
        return redirect('my_reports')
    
    return render(request, 'reports/report_detail.html', {'report': report})


def profile(request):
    """User profile and report summary"""
    if request.user.is_authenticated:
        user_reports = Report.objects.filter(user=request.user).order_by('-created_at')
    else:
        user_reports = Report.objects.filter(id__in=request.session.get('reported_ids', [])).order_by('-created_at')

    stats = {
        'total_reports': user_reports.count(),
        'active_reports': user_reports.filter(status__in=['received', 'assigned', 'scheduled']).count(),
        'completed_reports': user_reports.filter(status='completed').count(),
    }

    return render(request, 'reports/profile.html', {
        'user_reports': user_reports,
        'stats': stats,
    })