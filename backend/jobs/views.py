from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import Job
from .serializers import JobSerializer


class JobViewSet(viewsets.ModelViewSet):
    """ViewSet for Job model"""
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    
    def get_queryset(self):
        """Filter jobs based on query parameters"""
        queryset = Job.objects.all()
        
        # Search filter
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(company__icontains=search) |
                Q(description__icontains=search)
            )
        
        # Location filter
        location = self.request.query_params.get('location', None)
        if location:
            queryset = queryset.filter(location__icontains=location)
        
        # Type filter
        job_type = self.request.query_params.get('type', None)
        if job_type:
            queryset = queryset.filter(type=job_type)
        
        return queryset
    
    def list(self, request, *args, **kwargs):
        """Override list to match Express API format"""
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({'jobs': serializer.data, 'count': len(serializer.data)})
    
    def retrieve(self, request, *args, **kwargs):
        """Override retrieve to match Express API format"""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({'job': serializer.data})
    
    def create(self, request, *args, **kwargs):
        """Override create to match Express API format"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response({'job': serializer.data}, status=status.HTTP_201_CREATED, headers=headers)
    
    def update(self, request, *args, **kwargs):
        """Override update to match Express API format"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        if getattr(instance, '_prefetched_objects_cache', None):
            instance._prefetched_objects_cache = {}
        
        return Response({'job': serializer.data})
    
    def destroy(self, request, *args, **kwargs):
        """Override destroy to match Express API format"""
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({'message': 'Job deleted successfully', 'job': self.get_serializer(instance).data})
