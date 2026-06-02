from django.db.models.signals import post_save
from django.dispatch import receiver
from reports.models import AccidentReport, EmergencyResponse
from .models import Notification
from accounts.models import Profile
from django.contrib.auth.models import User

@receiver(post_save, sender=AccidentReport)
def notify_authorities(sender, instance, created, **kwargs):
    if created:
        # 1. Notify Ambulance Drivers if needed
        if instance.need_ambulance:
            ambulance_drivers = User.objects.filter(profile__role='ambulance_driver')
            for driver in ambulance_drivers:
                Notification.objects.create(
                    user=driver,
                    message=f"EMERGENCY: Ambulance needed at {instance.area} for {instance.emergency_type}",
                    priority='high'
                )

        # 2. Notify Authorities based on Type
        # General Broadcast to Police/Hospital for now
        authorities = User.objects.filter(profile__role__in=['admin', 'police_admin', 'hospital_admin', 'fire_force_admin', 'traffic_police'])
        for auth in authorities:
            Notification.objects.create(
                user=auth,
                message=f"New Incident: {instance.emergency_type} at {instance.area}",
                priority='normal'
            )

@receiver(post_save, sender=EmergencyResponse)
def notify_user_of_response(sender, instance, created, **kwargs):
    if created or instance.status == 'Accepted':
        # Notify the user who reported
        reporter = instance.accident.user
        responder_name = instance.responder.profile.organization_name or instance.responder.username
        role_display = instance.responder.profile.get_role_display()
        
        Notification.objects.create(
            user=reporter,
            message=f"UPDATE: Your report has been ACCEPTED by {responder_name} ({role_display}).",
            priority='high'
        )
