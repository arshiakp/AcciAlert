from django.db import models
from django.contrib.auth.models import User

class AccidentReport(models.Model):

    ACCIDENT_TYPE = [
        ('Minor', 'Minor Accident'),
        ('Major', 'Major Accident'),
        ('Fatal', 'Fatal Accident'),
    ]

    EMERGENCY_TYPE = [
        ('Road Accident', 'Road Accident'),
        ('Landslide', 'Landslide'),
        ('Road Block', 'Road Block'),
        ('Flooded Road', 'Flooded Road'),
        ('Fallen Tree / Debris', 'Fallen Tree / Debris'),
        ('Natural Disaster', 'Natural Disaster'),
        ('Other', 'Other'),
    ]

    STATUS = [
        ('Reported', 'Reported'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    accident_type = models.CharField(max_length=20, choices=ACCIDENT_TYPE, verbose_name="Severity")
    emergency_type = models.CharField(max_length=50, choices=EMERGENCY_TYPE, default='Road Accident')
    need_ambulance = models.BooleanField(default=False, verbose_name="Need Ambulance?")
    description = models.TextField()
    photo = models.ImageField(upload_to='accident_reports/photos/', blank=True, null=True)
    video = models.FileField(upload_to='accident_reports/videos/', blank=True, null=True)
    location = models.CharField(max_length=255, help_text="GPS Coordinates or Specific Location")
    area = models.CharField(max_length=100, help_text="City or District")
    deaths = models.PositiveIntegerField(default=0, help_text="Number of casualties (if any)")
    status = models.CharField(max_length=20, choices=STATUS, default='Reported')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.emergency_type} - {self.area} ({self.status})"

class EmergencyResponse(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Accepted', 'Accepted'),
        ('Rejected', 'Rejected'),
    ]

    accident = models.ForeignKey(AccidentReport, on_delete=models.CASCADE, related_name='responses')
    responder = models.ForeignKey(User, on_delete=models.CASCADE)
    responder_role = models.CharField(max_length=50) # Snapshot of role at time of response
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.responder.username} ({self.responder_role}) - {self.status}"
