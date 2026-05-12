from rest_framework import serializers
from .models import Application

class ApplicationSerializer(serializers.ModelSerializer):
    applicant_name = serializers.SerializerMethodField()
    job_title = serializers.SerializerMethodField()
    status_badge = serializers.SerializerMethodField()

    class Meta:
        model = Application
        fields = [
            'id', 'job', 'job_title', 'applicant', 'applicant_name',
            'cover_letter', 'resume', 'status', 'status_badge',
            'applied_at', 'employer_notes'
        ]
        read_only_fields = ['applicant', 'applied_at', 'status', 'employer_notes']

    def get_applicant_name(self, obj):
        return obj.applicant.get_full_name() or obj.applicant.username

    def get_job_title(self, obj):
        return obj.job.title

    def get_status_badge(self, obj):
        return obj.get_status_badge()
