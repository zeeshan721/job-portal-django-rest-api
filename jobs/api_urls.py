from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import JobViewSet, CategoryViewSet

router = DefaultRouter()
router.register(r'', JobViewSet, basename='job')
router.register(r'categories', CategoryViewSet, basename='category')

urlpatterns = router.urls
