
# from django.urls import path

# from AcciAlert_Project import analytics


# urlpatterns = [
#     path('analytics/', analytics,name='analytics'),


# ]

from django.urls import path
from .views import analytics_dashboard

urlpatterns = [
    path('', analytics_dashboard, name='analytics_dashboard'),
]
