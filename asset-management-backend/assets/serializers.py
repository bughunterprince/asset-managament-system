from rest_framework import serializers
from .models import Asset
from django.contrib.auth.models import User

class AssetSerializer(serializers.ModelSerializer):
    added_by_username = serializers.CharField(source='added_by.username', read_only=True)
    
    class Meta:
        model = Asset
        fields = ['id', 'name', 'category', 'condition', 'location', 'date', 'quantity', 
                 'needs_maintenance', 'added_by', 'added_by_username', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at', 'added_by']

    def create(self, validated_data):
        # Set the added_by field to the current user
        validated_data['added_by'] = self.context['request'].user
        return super().create(validated_data)
