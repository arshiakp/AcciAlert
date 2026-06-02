from django.urls import path
from .views import notifications_list, check_notifications, mark_as_read

urlpatterns = [
    path('', notifications_list, name='notifications'),
    path('check/', check_notifications, name='check_notifications'),
    path('mark-read/<int:note_id>/', mark_as_read, name='mark_notification_read'),
]