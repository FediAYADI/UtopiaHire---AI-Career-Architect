"""
URL configuration for utopiahire project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.http import JsonResponse
from . import views

def health_check(request):
    """Health check endpoint"""
    from django.utils import timezone
    return JsonResponse({
        'status': 'ok',
        'timestamp': timezone.now().isoformat(),
        'environment': 'development'
    })

def api_root(request):
    """API root endpoint"""
    return JsonResponse({
        'message': 'UtopiaHire API - Welcome!',
        'version': '1.0.0',
        'endpoints': {
            'health': '/api/health',
            'jobs': '/api/jobs',
            'applications': '/api/applications',
            'auth': '/api/auth'
        }
    })

urlpatterns = [
    # Admin panel
    path('admin/', admin.site.urls),
    
    # API endpoints - These must come BEFORE the catch-all pattern
    path('api/health', health_check, name='health'),
    path('api/auth/', include('auth_app.urls')),
    path('api/jobs/', include('jobs.urls')),
    path('api/applications/', include('applications.urls')),
    path('api/resume/', include('resume_reviewer.urls')),
    path('api/', api_root, name='api_root'),
    
    # Serve static files (CSS, JS, images) from root directory
    re_path(r'^(?P<file_path>css/.*|js/.*|favicon\.svg|styles\.css|script\.js|api-config\.js|header\.html|footer\.html)$', views.serve_frontend_file, name='static_files'),
    
    # Serve HTML files and other frontend files
    # This must be last to catch all remaining URLs
    re_path(r'^(?P<file_path>.*)$', views.serve_frontend_file, name='frontend'),
]
