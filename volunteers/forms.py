from django import forms
from django.contrib.auth.models import User
from .models import Volunteer, Opportunity, Application, ImpactReport
from django.core.validators import EmailValidator


class VolunteerRegistrationForm(forms.ModelForm):
    """Form for volunteer registration."""
    
    password = forms.CharField(widget=forms.PasswordInput, label="Password")
    confirm_password = forms.CharField(widget=forms.PasswordInput, label="Confirm Password")
    
    class Meta:
        model = Volunteer
        fields = [
            'first_name', 'last_name', 'email', 'phone', 'date_of_birth', 'gender',
            'address', 'city', 'country', 'skills', 'availability', 'hours_available',
            'motivation', 'emergency_contact_name', 'emergency_contact_phone', 'profile_picture'
        ]
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'address': forms.Textarea(attrs={'rows': 3}),
            'motivation': forms.Textarea(attrs={'rows': 4}),
            'skills': forms.TextInput(attrs={'placeholder': 'e.g., Teaching, First Aid, Computer Skills'}),
        }
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        
        return cleaned_data


class VolunteerProfileForm(forms.ModelForm):
    """Form for updating volunteer profile."""
    
    class Meta:
        model = Volunteer
        fields = [
            'first_name', 'last_name', 'phone', 'address', 'city', 'country',
            'skills', 'availability', 'hours_available', 'motivation',
            'emergency_contact_name', 'emergency_contact_phone', 'profile_picture'
        ]
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'motivation': forms.Textarea(attrs={'rows': 4}),
            'skills': forms.TextInput(attrs={'placeholder': 'e.g., Teaching, First Aid, Computer Skills'}),
        }


class OpportunityForm(forms.ModelForm):
    """Form for creating/editing volunteer opportunities."""
    
    class Meta:
        model = Opportunity
        fields = [
            'title', 'description', 'category', 'required_skills', 'location',
            'start_date', 'end_date', 'time_commitment', 'volunteers_needed', 'status'
        ]
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 4}),
            'required_skills': forms.TextInput(attrs={'placeholder': 'e.g., Teaching, Communication, Teamwork'}),
        }


class ApplicationForm(forms.ModelForm):
    """Form for applying to volunteer opportunities."""
    
    class Meta:
        model = Application
        fields = ['cover_letter']
        widgets = {
            'cover_letter': forms.Textarea(attrs={'rows': 6, 'placeholder': 'Explain why you are interested in this opportunity and how your skills match the requirements.'}),
        }


class ImpactReportForm(forms.ModelForm):
    """Form for submitting impact reports."""
    
    class Meta:
        model = ImpactReport
        fields = ['opportunity', 'hours_logged', 'date', 'description', 'beneficiaries_reached']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }
