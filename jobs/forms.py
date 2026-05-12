from django import forms
from .models import Job, Category

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = [
            'title', 'category', 'description', 'requirements', 
            'responsibilities', 'skills_required', 'job_type',
            'experience_level', 'location', 'is_remote',
            'salary_min', 'salary_max', 'deadline', 'status'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'requirements': forms.Textarea(attrs={'rows': 4}),
            'responsibilities': forms.Textarea(attrs={'rows': 4}),
            'deadline': forms.DateInput(attrs={'type': 'date'}),
            'skills_required': forms.TextInput(attrs={'placeholder': 'e.g. Python, Django, PostgreSQL'}),
        }

class JobSearchForm(forms.Form):
    q = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'Job title or keyword...'}))
    location = forms.CharField(required=False, widget=forms.TextInput(attrs={'placeholder': 'City or remote...'}))
    category = forms.ModelChoiceField(queryset=Category.objects.all(), required=False, empty_label="All Categories")
    job_type = forms.ChoiceField(choices=[('', 'All Types')] + list(Job.JOB_TYPE), required=False)
    experience_level = forms.ChoiceField(choices=[('', 'All Levels')] + list(Job.EXPERIENCE_LEVEL), required=False)
