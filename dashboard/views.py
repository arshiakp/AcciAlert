from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import models
from reports.models import AccidentReport

@login_required
def dashboard_view(request):
    # Role-based Redirection
    role = getattr(request.user.profile, 'role', 'general_user')
    
    if role == 'general_user':
        return redirect('user_reports')
    
    if role == 'admin':
        reports = AccidentReport.objects.all().order_by('-created_at').prefetch_related('responses__responder')
        total = reports.count()
        deaths = reports.aggregate(total_deaths=models.Sum('deaths'))['total_deaths'] or 0
        return render(request, 'dashboard/admin_dashboard.html', {
            'reports': reports,
            'total': total,
            'deaths': deaths
        })

    # For other Authority roles (Police, Hospital, etc.)
    reports = AccidentReport.objects.all().order_by('-created_at')
    total = reports.count()
    deaths = sum([r.deaths for r in reports])

    return render(request, 'dashboard/authority_dashboard.html', {
        'reports': reports,
        'total': total,
        'deaths': deaths
    })

@login_required
def admin_user_management(request):
    if not request.user.profile.role == 'admin':
        return redirect('dashboard')
    
    users = User.objects.all().select_related('profile').order_by('-date_joined')
    return render(request, 'dashboard/admin_user_management.html', {'users': users})

@login_required
def admin_delete_user(request, user_id):
    if not request.user.profile.role == 'admin':
        return redirect('dashboard')
    
    user_to_delete = get_object_or_404(User, id=user_id)
    if not user_to_delete.is_superuser: # Don't delete themselves or other superusers easily
        user_to_delete.delete()
    return redirect('admin_user_management')

@login_required
def admin_allocate(request, report_id):
    if not request.user.profile.role == 'admin':
        return redirect('dashboard')
    
    report = get_object_or_404(AccidentReport, id=report_id)
    
    if request.method == 'POST':
        role_to_allocate = request.POST.get('responder_role')
        # Find a user with this role
        responders = User.objects.filter(profile__role=role_to_allocate)
        if responders.exists():
            responder = responders.first() # In a real app, maybe choose based on proximity
            from reports.models import EmergencyResponse
            # Create or update response
            EmergencyResponse.objects.update_or_create(
                accident=report,
                responder=responder,
                defaults={'responder_role': role_to_allocate, 'status': 'Accepted'}
            )
            # update report status
            report.status = 'In Progress'
            report.save()
            
    return redirect('dashboard')
