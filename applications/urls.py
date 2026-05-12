from django.urls import path
from . import views

app_name = 'applications'

urlpatterns = [
    path('apply/<int:job_pk>/', views.apply_job, name='apply_job'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('job/<int:job_pk>/applications/', views.job_applications, name='job_applications'),
    path('<int:pk>/status/', views.update_application_status, name='update_status'),
    path('<int:pk>/withdraw/', views.withdraw_application, name='withdraw'),
]
