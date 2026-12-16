from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import todo
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.reverse import reverse
from .serializers import TodoSerializer
from rest_framework.authtoken.views import Token



# Create your views here.

class TodoListCreateView(ListCreateAPIView):
    
    serializer_class = TodoSerializer
    
    def perform_create(self, serializer):
            serializer.save(User=self.request.user)
            
    def get_queryset(self):
        return todo.objects.filter(User=self.request.user)
    
class TodoRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    
    serializer_class = TodoSerializer
    
    def get_queryset(self):
            return todo.objects.filter(User=self.request.user)

class rootAPIView(APIView):
    def get(self, request):
        return Response({"todo-list-create":reverse('todo-list-create', request=request)})
    


