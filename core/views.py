from django.shortcuts import render

# Create your views here.
# from django.shortcuts import render

def home(request):
    return render(request, 'core/home.html')

def emergency_contacts(request):
    return render(request, 'core/emergency_contacts.html')
