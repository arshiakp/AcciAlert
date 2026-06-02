from django import forms
from django.contrib.auth.models import User
from .models import Profile

class UserRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            'phone', 'address', 'aadhar_number', 'profile_image',
            'organization_image', 'organization_name', 'vehicle_number', 
            'badge_number', 'availability_status'
        ]
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3, 'class': 'glass-input'}),
            'phone': forms.TextInput(attrs={'class': 'glass-input'}),
            'organization_name': forms.TextInput(attrs={'class': 'glass-input'}),
            'vehicle_number': forms.TextInput(attrs={'class': 'glass-input'}),
            'badge_number': forms.TextInput(attrs={'class': 'glass-input'}),
            'aadhar_number': forms.TextInput(attrs={'class': 'glass-input', 'placeholder': '12-digit Aadhaar Number', 'maxlength': '12'}),
        }

    def clean_aadhar_number(self):
        aadhar = self.cleaned_data.get('aadhar_number')
        if aadhar and (not aadhar.isdigit() or len(aadhar) != 12):
            raise forms.ValidationError("Aadhaar number must be exactly 12 digits.")
        return aadhar

class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'glass-input'}),
            'email': forms.EmailInput(attrs={'class': 'glass-input'}),
        }

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("password") != cleaned_data.get("confirm_password"):
            self.add_error("confirm_password", "Passwords do not match")
