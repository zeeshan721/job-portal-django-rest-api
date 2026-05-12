from rest_framework import generics, permissions
from rest_framework.exceptions import ValidationError
from .models import Application
from .serializers import ApplicationSerializer

class ApplicationListCreateView(generics.ListCreateAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_seeker():
            return Application.objects.filter(applicant=user)
        elif user.is_employer():
            return Application.objects.filter(job__employer=user)
        return Application.objects.none()

    def perform_create(self, serializer):
        user = self.request.user
        if not user.is_seeker():
            raise ValidationError("Only seekers can apply.")
        job = serializer.validated_data['job']
        if Application.objects.filter(job=job, applicant=user).exists():
            raise ValidationError("You have already applied to this job.")
        serializer.save(applicant=user)

class ApplicationDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Application.objects.filter(applicant=self.request.user)
