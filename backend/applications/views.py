from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Application
from .serializers import ApplicationSerializer


class ApplicationViewSet(viewsets.ModelViewSet):
    """ViewSet for Application model"""
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer
    
    def list(self, request, *args, **kwargs):
        """Override list to match Express API format"""
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({'applications': serializer.data, 'count': len(serializer.data)})
    
    def retrieve(self, request, *args, **kwargs):
        """Override retrieve to match Express API format"""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({'application': serializer.data})
    
    def create(self, request, *args, **kwargs):
        """Override create to match Express API format"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response({
            'message': 'Application submitted successfully',
            'application': serializer.data
        }, status=status.HTTP_201_CREATED, headers=headers)
    
    def update(self, request, *args, **kwargs):
        """Override update to match Express API format"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        if getattr(instance, '_prefetched_objects_cache', None):
            instance._prefetched_objects_cache = {}
        
        return Response({'application': serializer.data})
    
    def destroy(self, request, *args, **kwargs):
        """Override destroy to match Express API format"""
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({'message': 'Application deleted successfully'})
    
    @action(detail=True, methods=['patch'])
    def update_status(self, request, pk=None):
        """Custom endpoint to update application status"""
        application = self.get_object()
        status_value = request.data.get('status')
        
        if not status_value:
            return Response({'error': 'Status is required'}, status=status.HTTP_400_BAD_REQUEST)
        
        if status_value not in ['pending', 'reviewed', 'contacted', 'archived']:
            return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
        
        application.status = status_value
        application.save()
        
        serializer = self.get_serializer(application)
        return Response(serializer.data)
