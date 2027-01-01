from django.shortcuts import render
from .serializers import ClientSerializer
from .models import Token
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.throttling import ScopedRateThrottle
from django.contrib.auth import login, logout, authenticate
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import status as s
"""
You'll likely want about 4 classes in this views.py:
remember users are not CRUD so ensure to to allow for all user actions
"""


class RegisterUser(APIView):
    authentication_classes = []
    permission_classes = [ AllowAny ]
    throttle_classes = [ ScopedRateThrottle ]
    throttle_scope = "auth"
    
    def post(self, request):
        request_data = request.data.copy()
        ser_client = ClientSerializer(
            data = request_data
        )
        ser_client.is_valid(raise_exception=True)
        user = ser_client.save()
        login(request, user)
        return Response({'client': user.email, 'token': user.auth_token.key}, status = s.HTTP_201_CREATED)
    
class LogIn(APIView):
    authentication_classes = []
    permission_classes = [ AllowAny ]
    throttle_classes = [ ScopedRateThrottle ]
    throttle_scope = "auth"
    
    def post(self, request):
        request_data = request.data.copy()
        email = request_data.get("email")
        password = request_data.get("password")
        user = authenticate(
            request=request, 
            email = email,
            password = password
        )
        if password is None:
        # if not password:
            return Response({'password': "Password cannot be blank"}, status=s.HTTP_400_BAD_REQUEST)
        if not user:
            return Response({'detail': "No user matching credentials"}, status=s.HTTP_401_UNAUTHORIZED)
        Token.objects.get_or_create(user=user) 
        login(request, user=user)
        return Response({'client': user.email, 'token': user.auth_token.key}, status=s.HTTP_200_OK)
       

class LogOut(APIView):
    # authentication_classes = [TokenAuthentication] uses default in settings
    # permission_classes = [IsAuthenticated] uses default in settings
    
    def post(self, request):
        user = request.user
        user.auth_token.delete()
        logout(request)
        return Response(status=s.HTTP_204_NO_CONTENT)    

class Me(APIView):
    # authentication_classes = [TokenAuthentication] uses default in settings
    # permission_classes = [IsAuthenticated] uses default in settings
    
    def get(self, request):
        ser_user = ClientSerializer(
            request.user,
            data = request.data,
            partial=True
        )
        ser_user.is_valid(raise_exception=True)
        return Response({'email': ser_user.data["email"]}, status=s.HTTP_200_OK)
        
    def patch(self, request):
        ser_user = ClientSerializer(
            request.user,
            data = request.data,
            partial=True
        )
        ser_user.is_valid(raise_exception=True)
        ser_user.save() 
        return Response({'email': ser_user.data["email"]}, status=s.HTTP_200_OK)


