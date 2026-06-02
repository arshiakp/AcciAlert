import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'AcciAlert_Project.settings')
django.setup()

from django.contrib.auth.models import User
from accounts.models import Profile

def create_seed_users():
    users_data = [
        {'username': 'admin_user', 'role': 'admin', 'is_superuser': True},
        {'username': 'ambulance1', 'role': 'ambulance_driver', 'vehicle_number': 'KL-01-AB-1234'},
        {'username': 'volunteer1', 'role': 'emergency_volunteer'},
        {'username': 'hospital1', 'role': 'hospital_admin', 'organization_name': 'City Hospital'},
        {'username': 'fire1', 'role': 'fire_force_admin', 'organization_name': 'Central Fire Station'},
        {'username': 'police1', 'role': 'police_admin', 'organization_name': 'Central Police Station', 'badge_number': 'P-101'},
        {'username': 'traffic1', 'role': 'traffic_police', 'organization_name': 'Traffic Control Unit', 'badge_number': 'T-202'},
        {'username': 'user1', 'role': 'general_user'},
    ]

    print("Creating seed users...")
    password = 'password123'

    for data in users_data:
        username = data['username']
        role = data['role']
        
        # Check if user exists
        if User.objects.filter(username=username).exists():
            print(f"User {username} already exists.")
            continue

        # Create User
        if data.get('is_superuser'):
            user = User.objects.create_superuser(username=username, email=f'{username}@example.com', password=password)
            print(f"Created Superuser: {username}")
        else:
            user = User.objects.create_user(username=username, email=f'{username}@example.com', password=password)
            print(f"Created User: {username}")

        # Update Profile
        profile, created = Profile.objects.get_or_create(user=user)
        profile.role = role
        profile.phone = '9876543210'
        profile.address = 'Test Address, City'
        
        if 'organization_name' in data:
            profile.organization_name = data['organization_name']
        if 'vehicle_number' in data:
            profile.vehicle_number = data['vehicle_number']
        if 'badge_number' in data:
            profile.badge_number = data['badge_number']
        
        profile.save()
        print(f" - Profile updated to {role}")

    print("\n---------------------------------------------------")
    print(f"All users created with password: {password}")
    print("---------------------------------------------------")

if __name__ == '__main__':
    create_seed_users()
