from django.contrib import admin
from .models import Job, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'employer', 'category', 'job_type', 'status', 'created_at']
    list_filter = ['status', 'job_type', 'experience_level', 'category']
    search_fields = ['title', 'description']
    date_hierarchy = 'created_at'
