

# from django.urls import path

# from AcciAlert_Project import report 


# urlpatterns = [
#     path('report/',report,name='report'),

# ]



from django.urls import path
# from .views import report_accident, user_reports
from .views import report_selection, report_traffic, report_emergency, user_reports, accept_report, reject_report, resolve_report, delete_report
# from .views import report_accident, my_reports



urlpatterns = [
    path('report/', report_selection, name='report_accident'), # Keep name to avoid breaking navbar
    path('report/traffic/', report_traffic, name='report_traffic'),
    path('report/emergency/', report_emergency, name='report_emergency'),
    path('report/delete/<int:report_id>/', delete_report, name='delete_report'),
    path('user-reports/', user_reports, name='user_reports'),
    path('accept/<int:report_id>/', accept_report, name='accept_report'),
    path('reject/<int:report_id>/', reject_report, name='reject_report'),
    path('resolve/<int:report_id>/', resolve_report, name='resolve_report'),
]
