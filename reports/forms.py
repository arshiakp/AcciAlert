from django import forms
from .models import AccidentReport

class TrafficAccidentForm(forms.ModelForm):
    class Meta:
        model = AccidentReport
        fields = [
             'accident_type', 'description', 
            'location', 'area', 'deaths', 'need_ambulance', 'photo', 'video'
        ]
        widgets = {
            'accident_type': forms.Select(attrs={'class': 'glass-input'}),
            'description': forms.Textarea(attrs={'class': 'glass-input', 'rows': 4, 'placeholder': 'Describe the accident...'}),
            'location': forms.TextInput(attrs={'class': 'glass-input', 'placeholder': 'GPS or Landmark'}),
            'area': forms.TextInput(attrs={'class': 'glass-input', 'placeholder': 'City/Area'}),
            'deaths': forms.NumberInput(attrs={'class': 'glass-input'}),
            'photo': forms.FileInput(attrs={'class': 'glass-input-file', 'accept': 'image/*', 'capture': 'environment'}),
            'video': forms.FileInput(attrs={'class': 'glass-input-file', 'accept': 'video/*', 'capture': 'environment'}),
        }

class EmergencyReportForm(forms.ModelForm):
    class Meta:
        model = AccidentReport
        fields = [
            'emergency_type', 'accident_type', 'description', 
            'location', 'area', 'need_ambulance', 'photo', 'video'
        ]
        widgets = {
            'emergency_type': forms.Select(attrs={'class': 'glass-input'}),
            'accident_type': forms.Select(attrs={'class': 'glass-input'}), # Severity
            'description': forms.Textarea(attrs={'class': 'glass-input', 'rows': 4, 'placeholder': 'Describe the hazard/emergency...'}),
            'location': forms.TextInput(attrs={'class': 'glass-input', 'placeholder': 'GPS or Landmark'}),
            'area': forms.TextInput(attrs={'class': 'glass-input', 'placeholder': 'City/Area'}),
            'photo': forms.FileInput(attrs={'class': 'glass-input-file', 'accept': 'image/*', 'capture': 'environment'}),
            'video': forms.FileInput(attrs={'class': 'glass-input-file', 'accept': 'video/*', 'capture': 'environment'}),
        }
