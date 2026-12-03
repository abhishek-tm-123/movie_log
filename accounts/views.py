from django.shortcuts import render

# Create your views here.
from rest_framework.generics import CreateAPIView

from accounts.serializers import AdminSerializer


class AdminSignUpView(CreateAPIView):
    
    serializer_class = AdminSerializer
    
