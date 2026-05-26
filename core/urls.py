from django.urls import path
from . import views

urlpatterns = [
    path('analytics/', views.course_analytics_view, name='course_analytics'),
    path('transaction/', views.enroll_student_view, name='transaction_demo')#Практическая 31
]