from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.db.models import Count, Sum
from django.contrib.auth.decorators import login_required
from reports.models import AccidentReport

@login_required
def analytics_dashboard(request):
    # Filter Logic
    area_filter = request.GET.get('area')
    type_filter = request.GET.get('type')
    
    reports = AccidentReport.objects.all()
    
    if area_filter:
        reports = reports.filter(area__icontains=area_filter)
    if type_filter:
        reports = reports.filter(accident_type=type_filter)

    total_accidents = reports.count()
    
    total_deaths = reports.aggregate(
        Sum('deaths')
    )['deaths__sum'] or 0

    # Severity Analysis (Pie Chart Data)
    severity_data = list(reports.values('accident_type').annotate(count=Count('id')))
    
    # Emergency Type Analysis (Bar Chart Data)
    cause_data = list(reports.values('emergency_type').annotate(count=Count('id')))

    # Area Analysis (Bar Chart Data)
    area_data = list(reports.values('area').annotate(count=Count('id')).order_by('-count')[:5])

    # Map Data
    map_data = list(reports.values('location', 'area', 'emergency_type', 'accident_type'))

    context = {
        'total_accidents': total_accidents,
        'total_deaths': total_deaths,
        'severity_data': severity_data,
        'cause_data': cause_data,
        'area_data': area_data,
        'map_data': map_data,
    }

    return render(request, 'analytics/dashboard.html', context)
