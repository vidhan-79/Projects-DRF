from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from . serializer import UserSerializer
# Create your views here.


class LogoutAPIView(APIView):
    def post(self, request):
        request.user.auth_token.delete()
        return Response({"message": "Logged out successfully."}, status=200)
    
class RegisterAPIView(APIView):
    permission_classes = []  # Allow any user (authenticated or not) to access this view
    
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "User registered successfully."}, status=201)
        