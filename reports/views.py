from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import AccidentReport, EmergencyResponse
from .forms import TrafficAccidentForm, EmergencyReportForm

@login_required
def report_selection(request):
    return render(request, 'reports/report_selection.html')

@login_required
def report_traffic(request):
    if request.method == 'POST':
        form = TrafficAccidentForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save(commit=False)
            report.user = request.user
            report.emergency_type = 'Road Accident' # Auto-set
            report.save()
            _trigger_notifications(report, request.user)
            messages.success(request, 'Traffic accident reported successfully!')
            return redirect('user_reports')
        else:
             messages.error(request, 'Please correct the errors explicitly.')
    else:
        form = TrafficAccidentForm()
    return render(request, 'reports/report_traffic.html', {'form': form})

@login_required
def report_emergency(request):
    if request.method == 'POST':
        form = EmergencyReportForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save(commit=False)
            report.user = request.user
            # emergency_type is chosen by user in this form
            report.save()
            _trigger_notifications(report, request.user)
            messages.success(request, 'Emergency reported successfully!')
            return redirect('user_reports')
        else:
             messages.error(request, 'Please correct the errors explicitly.')
    else:
        form = EmergencyReportForm()
    return render(request, 'reports/report_emergency.html', {'form': form})

def _trigger_notifications(report, current_user):
    from notifications.models import Notification
    from accounts.models import Profile
    
    # Logic for High Priority
    is_major = report.accident_type in ['Major', 'Fatal'] or report.deaths > 0
    is_emergency = report.emergency_type in ['Landslide', 'Flooded Road', 'Natural Disaster']
    
    priority = 'high' if (is_major or is_emergency) else 'normal'

    # 1. Notify Authorities & Responders
    # Standard: Police, Hospital
    # Emergency/Major: + Ambulance, Volunteer, Traffic Police
    roles_to_notify = ['police_admin', 'hospital_admin']
    if priority == 'high':
        roles_to_notify.extend(['ambulance_driver', 'emergency_volunteer', 'traffic_police', 'fire_force_admin'])
    
    # If ambulance specifically needed, ensure it's in the list and maybe send a more urgent message
    if report.need_ambulance and 'ambulance_driver' not in roles_to_notify:
        roles_to_notify.append('ambulance_driver')

    authorities = Profile.objects.filter(role__in=roles_to_notify)
    
    for auth in authorities:
        msg = f"New Alert: {report.emergency_type} at {report.area}. Severity: {report.accident_type}"
        if report.need_ambulance and auth.role == 'ambulance_driver':
            msg = f"URGENT: Ambulance requested for {report.emergency_type} at {report.area}!"
            
        Notification.objects.create(
            user=auth.user,
            message=msg,
            priority='high' if report.need_ambulance else priority
        )

    # 2. Notify Citizens (Traffic Alert) - simple broadcast
    citizens = Profile.objects.filter(role='general_user')
    for citizen in citizens:
        Notification.objects.create(
            user=citizen.user,
            message=f"Alert: {report.emergency_type} at {report.area}. caution advised.",
            priority=priority
        )


@login_required
def accept_report(request, report_id):
    report = get_object_or_404(AccidentReport, id=report_id)
    # Check if already responded
    response, created = EmergencyResponse.objects.get_or_create(
        accident=report,
        responder=request.user,
        defaults={'responder_role': request.user.profile.role, 'status': 'Accepted'}
    )
    if not created:
        response.status = 'Accepted'
        response.save()
    
    # Update report status if needed (e.g. to In Progress)
    if report.status == 'Reported':
        report.status = 'In Progress'
        report.save()
        
    return redirect('dashboard')

@login_required
def reject_report(request, report_id):
    report = get_object_or_404(AccidentReport, id=report_id)
    response, created = EmergencyResponse.objects.get_or_create(
        accident=report,
        responder=request.user,
        defaults={'responder_role': request.user.profile.role, 'status': 'Rejected'}
    )
    if not created:
        response.status = 'Rejected'
        response.save()
    return redirect('dashboard')

@login_required
def user_reports(request):
    reports = AccidentReport.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'reports/user_reports.html', {'reports': reports})

@login_required
def resolve_report(request, report_id):
    report = get_object_or_404(AccidentReport, id=report_id)
    report.status = 'Resolved'
    report.save()
    return redirect('dashboard')

@login_required
def delete_report(request, report_id):
    if not request.user.profile.role == 'admin':
        messages.error(request, "Permission Denied.")
        return redirect('dashboard')
    
    report = get_object_or_404(AccidentReport, id=report_id)
    report.delete()
    messages.success(request, "Incident report deleted.")
    return redirect('dashboard')
