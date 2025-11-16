from django.contrib import admin
from .models import Job

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'location', 'type', 'created_at')
    list_filter = ('type', 'location', 'created_at')
    search_fields = ('title', 'company', 'description')
    readonly_fields = ('created_at', 'updated_at')
