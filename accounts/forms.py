from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User, SeekerProfile, EmployerProfile

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=User.ROLE_CHOICES, widget=forms.RadioSelect)

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'role', 'password1', 'password2']

class LoginForm(AuthenticationForm):
    pass

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'phone', 'bio', 'location', 'website', 'profile_picture']
        widgets = {'bio': forms.Textarea(attrs={'rows': 3})}

class SeekerProfileForm(forms.ModelForm):
    class Meta:
        model = SeekerProfile
        fields = ['resume', 'skills', 'experience_years', 'education', 'linkedin', 'github']
        widgets = {'skills': forms.TextInput(attrs={'placeholder': 'e.g. Python, Django, React'})}

class EmployerProfileForm(forms.ModelForm):
    class Meta:
        model = EmployerProfile
        fields = ['company_name', 'company_logo', 'company_description', 'company_size', 'industry', 'founded_year']
        widgets = {'company_description': forms.Textarea(attrs={'rows': 4})}
