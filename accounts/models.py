from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    address = models.TextField(blank=True, null=True)
    aadhar_number = models.CharField(max_length=12, blank=True, null=True, unique=True, help_text="12-digit Aadhaar Number")
    role = models.CharField(
        max_length=20,
        choices=[
            ('general_user', 'General User'),
            ('ambulance_driver', 'Ambulance Driver'),
            ('emergency_volunteer', 'Emergency Volunteer'),
            ('hospital_admin', 'Hospital Admin'),
            ('fire_force_admin', 'Fire Force Admin'),
            ('police_admin', 'Police Admin'),
            ('traffic_police', 'Traffic Police'),
            ('admin', 'Admin'),
        ],
        default='general_user'
    )
    
    # Dynamic fields based on role
    organization_name = models.CharField(max_length=100, blank=True, null=True, help_text="Hospital Name or Station Name")
    vehicle_number = models.CharField(max_length=20, blank=True, null=True, help_text="For Ambulance/Vehicles")
    badge_number = models.CharField(max_length=50, blank=True, null=True, help_text="For Police/Traffic Police")
    id_proof = models.ImageField(upload_to='id_proofs/', blank=True, null=True)
    profile_image = models.ImageField(upload_to='profile_images/', blank=True, null=True, help_text="Personal photo")
    organization_image = models.ImageField(upload_to='org_images/', blank=True, null=True, help_text="Hospital photo, Police Station photo, etc.")
    availability_status = models.BooleanField(default=True, help_text="Available for emergency?")

    def __str__(self):
        return self.user.username
