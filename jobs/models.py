from django.db import models
from accounts.models import User, EmployerProfile

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    icon = models.CharField(max_length=50, default='briefcase', help_text="Bootstrap icon name")
    
    class Meta:
        verbose_name_plural = 'Categories'
    
    def __str__(self):
        return self.name

class Job(models.Model):
    JOB_TYPE = (
        ('full_time', 'Full Time'),
        ('part_time', 'Part Time'),
        ('contract', 'Contract'),
        ('internship', 'Internship'),
        ('remote', 'Remote'),
        ('freelance', 'Freelance'),
    )
    EXPERIENCE_LEVEL = (
        ('entry', 'Entry Level'),
        ('mid', 'Mid Level'),
        ('senior', 'Senior Level'),
        ('lead', 'Lead / Manager'),
    )
    STATUS = (
        ('active', 'Active'),
        ('closed', 'Closed'),
        ('draft', 'Draft'),
    )

    employer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posted_jobs')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='jobs')
    title = models.CharField(max_length=200)
    description = models.TextField()
    requirements = models.TextField()
    responsibilities = models.TextField(blank=True)
    skills_required = models.CharField(max_length=500, help_text="Comma separated skills")
    job_type = models.CharField(max_length=20, choices=JOB_TYPE, default='full_time')
    experience_level = models.CharField(max_length=10, choices=EXPERIENCE_LEVEL, default='entry')
    location = models.CharField(max_length=150)
    is_remote = models.BooleanField(default=False)
    salary_min = models.PositiveIntegerField(blank=True, null=True)
    salary_max = models.PositiveIntegerField(blank=True, null=True)
    deadline = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS, default='active')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    views_count = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} at {self.get_company_name()}"

    def get_company_name(self):
        try:
            return self.employer.employer_profile.company_name
        except:
            return self.employer.username

    def get_skills_list(self):
        return [s.strip() for s in self.skills_required.split(',') if s.strip()]

    def get_salary_display(self):
        if self.salary_min and self.salary_max:
            return f"PKR {self.salary_min:,} - {self.salary_max:,}"
        elif self.salary_min:
            return f"PKR {self.salary_min:,}+"
        return "Negotiable"

    @property
    def total_applications(self):
        return self.applications.count()
