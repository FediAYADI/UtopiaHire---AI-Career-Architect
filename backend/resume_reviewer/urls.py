"""
URL configuration for resume_reviewer app
"""
from django.urls import path
from . import views

urlpatterns = [
    path('review/', views.review_resume_api, name='review_resume'),
    path('generate/', views.generate_resume_api, name='generate_resume'),
]

