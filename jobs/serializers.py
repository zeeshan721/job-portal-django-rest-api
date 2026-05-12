from rest_framework import serializers
from .models import Job, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class JobSerializer(serializers.ModelSerializer):
    company_name = serializers.SerializerMethodField()
    salary_display = serializers.SerializerMethodField()
    skills_list = serializers.SerializerMethodField()
    total_applications = serializers.ReadOnlyField()

    class Meta:
        model = Job
        fields = [
            'id', 'title', 'category', 'company_name', 'description',
            'requirements', 'responsibilities', 'skills_required', 'skills_list',
            'job_type', 'experience_level', 'location', 'is_remote',
            'salary_min', 'salary_max', 'salary_display', 'deadline',
            'status', 'created_at', 'views_count', 'total_applications'
        ]
        read_only_fields = ['employer', 'created_at', 'views_count']

    def get_company_name(self, obj):
        return obj.get_company_name()

    def get_salary_display(self, obj):
        return obj.get_salary_display()

    def get_skills_list(self, obj):
        return obj.get_skills_list()
