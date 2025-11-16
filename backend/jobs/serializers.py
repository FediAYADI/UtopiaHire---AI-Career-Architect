from rest_framework import serializers
from .models import Job


class JobSerializer(serializers.ModelSerializer):
    """Serializer for Job model"""
    
    class Meta:
        model = Job
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')

