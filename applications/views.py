from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from jobs.models import Job
from .models import Application
from .forms import ApplicationForm, ApplicationStatusForm

@login_required
def apply_job(request, job_pk):
    job = get_object_or_404(Job, pk=job_pk, status='active')
    
    if not request.user.is_seeker():
        messages.error(request, 'Only job seekers can apply.')
        return redirect('jobs:job_detail', pk=job_pk)
    
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.warning(request, 'You have already applied to this job.')
        return redirect('jobs:job_detail', pk=job_pk)
    
    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.applicant = request.user
            # Use profile resume if no new resume uploaded
            if not application.resume:
                try:
                    application.resume = request.user.seeker_profile.resume
                except:
                    pass
            application.save()
            messages.success(request, f'Application submitted for {job.title}!')
            return redirect('applications:my_applications')
    else:
        form = ApplicationForm()
    return render(request, 'applications/apply.html', {'form': form, 'job': job})

@login_required
def my_applications(request):
    if not request.user.is_seeker():
        return redirect('jobs:employer_dashboard')
    applications = Application.objects.filter(applicant=request.user).select_related('job', 'job__employer')
    return render(request, 'applications/my_applications.html', {'applications': applications})

@login_required
def job_applications(request, job_pk):
    job = get_object_or_404(Job, pk=job_pk, employer=request.user)
    applications = Application.objects.filter(job=job).select_related('applicant')
    return render(request, 'applications/job_applications.html', {'job': job, 'applications': applications})

@login_required
def update_application_status(request, pk):
    application = get_object_or_404(Application, pk=pk, job__employer=request.user)
    if request.method == 'POST':
        form = ApplicationStatusForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, 'Application status updated!')
            return redirect('applications:job_applications', job_pk=application.job.pk)
    else:
        form = ApplicationStatusForm(instance=application)
    return render(request, 'applications/update_status.html', {'form': form, 'application': application})

@login_required
def withdraw_application(request, pk):
    application = get_object_or_404(Application, pk=pk, applicant=request.user)
    if request.method == 'POST':
        job_title = application.job.title
        application.delete()
        messages.success(request, f'Application for {job_title} withdrawn.')
        return redirect('applications:my_applications')
    return render(request, 'applications/withdraw_confirm.html', {'application': application})
