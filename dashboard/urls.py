
# from django.urls import path

# from AcciAlert_Project import dashboard


# urlpatterns = [
#     path('dashboard/', dashboard,name='dashboard'),

# ]

from django.urls import path
from .views import dashboard_view, admin_user_management, admin_delete_user, admin_allocate

urlpatterns = [
    path('', dashboard_view, name='dashboard'),
    path('users/', admin_user_management, name='admin_user_management'),
    path('users/delete/<int:user_id>/', admin_delete_user, name='admin_delete_user'),
    path('allocate/<int:report_id>/', admin_allocate, name='admin_allocate'),
]
