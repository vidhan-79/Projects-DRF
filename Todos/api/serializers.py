from rest_framework import serializers
from .models import todo
from django.contrib.auth.models import User


class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = todo
        fields = ['title', 'description', 'completed', 'created_at']
        


    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
        
