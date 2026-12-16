from rest_framework import serializers
from .models import todo


class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = todo
        fields = ['task_number', 'title', 'description', 'completed', 'created_at']
        read_only_fields = ['task_number', 'created_at']
