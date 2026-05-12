from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    # Frontend URLs
    path('', include('jobs.urls', namespace='jobs')),
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('applications/', include('applications.urls', namespace='applications')),
    # REST API URLs
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/jobs/', include('jobs.api_urls')),
    path('api/applications/', include('applications.api_urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
