import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'AcciAlert_Project.settings')
django.setup()

from django.contrib.auth.models import User
from accounts.models import Profile

def create_admin_user():
    username = 'Admin'
    email = 'admin@accialert.com'
    password = '#Admin@2023'

    if not User.objects.filter(username=username).exists():
        user = User.objects.create_superuser(username=username, email=email, password=password)
        print(f"Superuser '{username}' created successfully.")
    else:
        user = User.objects.get(username=username)
        user.set_password(password)
        user.is_superuser = True
        user.is_staff = True
        user.save()
        print(f"User '{username}' already exists. Password updated and superuser status ensured.")

    # Ensure profile exists and has the 'admin' role
    profile, created = Profile.objects.get_or_create(user=user)
    profile.role = 'admin'
    profile.aadhar_number = '000000000000' # Placeholder for admin
    profile.save()
    print(f"Profile for '{username}' updated with 'admin' role.")

if __name__ == '__main__':
    create_admin_user()
