from django.contrib import admin
from .models import Asset

@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'condition', 'location', 'quantity', 'needs_maintenance', 'added_by', 'created_at']
    list_filter = ['category', 'condition', 'needs_maintenance', 'created_at']
    search_fields = ['name', 'location', 'added_by__username']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'category', 'condition', 'location')
        }),
        ('Details', {
            'fields': ('date', 'quantity', 'needs_maintenance', 'added_by')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
