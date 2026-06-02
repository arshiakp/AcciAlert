# from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, ProfileForm, UserUpdateForm
from .models import Profile

def register_view(request):
    if request.method == 'POST':
        user_form = RegisterForm(request.POST)
        
        # Manually extract profile fields
        role = request.POST.get('role', 'general_user')
        phone = request.POST.get('phone', '')
        address = request.POST.get('address', '')
        organization_name = request.POST.get('organization_name', '')
        vehicle_number = request.POST.get('vehicle_number', '')
        badge_number = request.POST.get('badge_number', '')
        aadhar_number = request.POST.get('aadhar_number', '')
        
        id_proof = request.FILES.get('id_proof')
        profile_image = request.FILES.get('profile_image')
        organization_image = request.FILES.get('organization_image')

        if user_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()

            # Profile is created via signal
            profile = user.profile
            profile.role = role
            profile.phone = phone
            profile.address = address
            profile.organization_name = organization_name
            profile.vehicle_number = vehicle_number
            profile.badge_number = badge_number
            profile.aadhar_number = aadhar_number
            
            if id_proof:
                profile.id_proof = id_proof
            if profile_image:
                profile.profile_image = profile_image
            if organization_image:
                profile.organization_image = organization_image
                
            profile.save()

            login(request, user)
            messages.success(request, f"Welcome, {user.username}! Registration successful.")
            
            # Always redirect to report accident page
            return redirect('report_accident')
        else:
            for field, errors in user_form.errors.items():
                for error in errors:
                    messages.error(request, f"{field.capitalize()}: {error}")
    else:
        user_form = RegisterForm()

    role_param = request.GET.get('role', '')
    return render(request, 'accounts/register_fixed.html', {
        'user_form': user_form,
        'is_general_user': role_param == 'general_user',
        'is_responder': role_param == 'responder',
    })

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('report_accident')
        else:
            return render(request, 'accounts/login.html', {'error': 'Invalid credentials'})

    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def profile_view(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)
        
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileForm(instance=request.user.profile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'accounts/profile.html', context)
