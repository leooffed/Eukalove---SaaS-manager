from django.shortcuts import render
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from .models import User
from .serializers import RegisterSerializer, UserSerializer, EmployeeSerializer
from .permissions import IsOwner

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permissions_classes = [permissions.AllowAny]

class EmployeeListCreateView(generics.ListCreateAPIView):
    serializer_class = EmployeeSerializer
    permissions_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        return User.objects.filter(organization=self.request.user.organization, role='employee')
    
class MeView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permissions_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user
