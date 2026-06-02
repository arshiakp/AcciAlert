import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'AcciAlert_Project.settings')
django.setup()

from django.contrib.auth.models import User
from accounts.models import Profile

def create_test_user():
    username = 'testuser'
    password = 'password123'
    email = 'test@example.com'

    if User.objects.filter(username=username).exists():
        print(f"User '{username}' already exists. Resetting password...")
        user = User.objects.get(username=username)
        user.set_password(password)
        user.save()
    else:
        print(f"Creating user '{username}'...")
        user = User.objects.create_user(username=username, email=email, password=password)

    # Check/Create Profile
    if not hasattr(user, 'profile'):
        print("Creating profile for user...")
        Profile.objects.create(user=user, phone='1234567890', role='general_user')
    else:
        print("Profile already exists.")

    print(f"\nSUCCESS! You can now login with:\nUsername: {username}\nPassword: {password}")

if __name__ == '__main__':
    create_test_user()
