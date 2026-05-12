from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, LoginForm, UserUpdateForm, SeekerProfileForm, EmployerProfileForm
from .models import SeekerProfile, EmployerProfile

def register_view(request):
    if request.user.is_authenticated:
        return redirect('jobs:job_list')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Auto-create profile based on role
            if user.role == 'seeker':
                SeekerProfile.objects.create(user=user)
            else:
                EmployerProfile.objects.create(user=user, company_name=user.username)
            login(request, user)
            messages.success(request, f'Welcome {user.username}! Account created successfully.')
            return redirect('jobs:job_list')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('jobs:job_list')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect(request.GET.get('next', 'jobs:job_list'))
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('jobs:job_list')

@login_required
def profile_view(request):
    user = request.user
    context = {'user': user}
    if user.is_seeker():
        profile, _ = SeekerProfile.objects.get_or_create(user=user)
        context['profile'] = profile
    elif user.is_employer():
        profile, _ = EmployerProfile.objects.get_or_create(user=user, defaults={'company_name': user.username})
        context['profile'] = profile
    return render(request, 'accounts/profile.html', context)

@login_required
def edit_profile_view(request):
    user = request.user
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, request.FILES, instance=user)
        if user.is_seeker():
            profile, _ = SeekerProfile.objects.get_or_create(user=user)
            profile_form = SeekerProfileForm(request.POST, request.FILES, instance=profile)
        else:
            profile, _ = EmployerProfile.objects.get_or_create(user=user, defaults={'company_name': user.username})
            profile_form = EmployerProfileForm(request.POST, request.FILES, instance=profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('accounts:profile')
    else:
        user_form = UserUpdateForm(instance=user)
        if user.is_seeker():
            profile, _ = SeekerProfile.objects.get_or_create(user=user)
            profile_form = SeekerProfileForm(instance=profile)
        else:
            profile, _ = EmployerProfile.objects.get_or_create(user=user, defaults={'company_name': user.username})
            profile_form = EmployerProfileForm(instance=profile)
    return render(request, 'accounts/edit_profile.html', {'user_form': user_form, 'profile_form': profile_form})
