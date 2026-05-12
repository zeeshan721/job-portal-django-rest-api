from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Job, Category
from .forms import JobForm, JobSearchForm
from applications.models import Application

def job_list(request):
    jobs = Job.objects.filter(status='active').select_related('employer', 'category')
    form = JobSearchForm(request.GET)
    
    if form.is_valid():
        q = form.cleaned_data.get('q')
        location = form.cleaned_data.get('location')
        category = form.cleaned_data.get('category')
        job_type = form.cleaned_data.get('job_type')
        exp_level = form.cleaned_data.get('experience_level')
        
        if q:
            jobs = jobs.filter(Q(title__icontains=q) | Q(description__icontains=q) | Q(skills_required__icontains=q))
        if location:
            jobs = jobs.filter(Q(location__icontains=location) | Q(is_remote=True))
        if category:
            jobs = jobs.filter(category=category)
        if job_type:
            jobs = jobs.filter(job_type=job_type)
        if exp_level:
            jobs = jobs.filter(experience_level=exp_level)

    paginator = Paginator(jobs, 9)
    page = request.GET.get('page')
    jobs = paginator.get_page(page)
    categories = Category.objects.all()
    
    return render(request, 'jobs/job_list.html', {
        'jobs': jobs,
        'form': form,
        'categories': categories,
        'total_jobs': Job.objects.filter(status='active').count(),
    })

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk, status='active')
    job.views_count += 1
    job.save(update_fields=['views_count'])
    
    has_applied = False
    if request.user.is_authenticated and request.user.is_seeker():
        has_applied = Application.objects.filter(job=job, applicant=request.user).exists()
    
    related_jobs = Job.objects.filter(category=job.category, status='active').exclude(pk=pk)[:3]
    
    return render(request, 'jobs/job_detail.html', {
        'job': job,
        'has_applied': has_applied,
        'related_jobs': related_jobs,
    })

@login_required
def job_create(request):
    if not request.user.is_employer():
        messages.error(request, 'Only employers can post jobs.')
        return redirect('jobs:job_list')
    
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.employer = request.user
            job.save()
            messages.success(request, 'Job posted successfully!')
            return redirect('jobs:job_detail', pk=job.pk)
    else:
        form = JobForm()
    
    return render(request, 'jobs/job_form.html', {
        'form': form,
        'title': 'Post a New Job',
        'categories': Category.objects.all()  
    })

@login_required
def job_update(request, pk):
    job = get_object_or_404(Job, pk=pk, employer=request.user)
    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job updated successfully!')
            return redirect('jobs:job_detail', pk=job.pk)
    else:
        form = JobForm(instance=job)
    
    return render(request, 'jobs/job_form.html', {
        'form': form,
        'title': 'Edit Job',
        'job': job,
        'categories': Category.objects.all()  
    })

@login_required
def job_delete(request, pk):
    job = get_object_or_404(Job, pk=pk, employer=request.user)
    if request.method == 'POST':
        job.delete()
        messages.success(request, 'Job deleted successfully!')
        return redirect('accounts:profile')
    return render(request, 'jobs/job_confirm_delete.html', {'job': job})

@login_required
def employer_dashboard(request):
    if not request.user.is_employer():
        return redirect('jobs:job_list')
    jobs = Job.objects.filter(employer=request.user).order_by('-created_at')
    total_applications = sum(j.total_applications for j in jobs)
    return render(request, 'jobs/employer_dashboard.html', {
        'jobs': jobs,
        'total_applications': total_applications,
    })
