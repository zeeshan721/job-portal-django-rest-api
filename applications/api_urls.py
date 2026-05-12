from django.urls import path
from .api_views import ApplicationListCreateView, ApplicationDetailView

urlpatterns = [
    path('', ApplicationListCreateView.as_view(), name='api_applications'),
    path('<int:pk>/', ApplicationDetailView.as_view(), name='api_application_detail'),
]
