
# from django.urls import path

# from AcciAlert_Project import core


# urlpatterns = [
#     path('core/', core,name='core'),

# ]

from django.urls import path
from .views import home, emergency_contacts

urlpatterns = [
    path('', home, name='home'),
    path('emergency-contacts/', emergency_contacts, name='emergency_contacts'),
]
