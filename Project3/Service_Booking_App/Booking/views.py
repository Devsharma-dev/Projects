from django.shortcuts import render
from rest_framework.generics import ListAPIView,CreateAPIView,UpdateAPIView
from .models import * 
from .serializers import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from rest_framework import generics,status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from django.core.exceptions import ObjectDoesNotExist

# # Create your views here.
    

class Login(generics.GenericAPIView):
    serializer_class = UserSerializer

    def post(self,request,*args,**kwargs):
        username = request.data.get('username')
        password=request.data.get('password')
        user =authenticate(username = username,password = password)
        if user:
            refresh  = RefreshToken.for_user(user)
            return Response({
                'refresh':str(refresh),
                'access':str(refresh.access_token),
            },status=status.HTTP_200_OK)
        return Response ({'error':"invalid credentials"},status=status.HTTP_401_UNAUTHORIZED)


class SubcategoryUserView(APIView):
    def post(self , request):
        serializers = Subcategories_serializers(data = request.data)
        if serializers.is_valid():
            user = serializers.save()
            return Response({"message": "User created successfully"}, status=status.HTTP_201_CREATED)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)


from rest_framework.views import APIView


class categoriesUserViews(APIView):
    def post(self , request):
        serializers = categories_serializers(data = request.data)
        if serializers.is_valid():
            user = serializers.save()
            return Response({"message": "User created successfully"}, status=status.HTTP_201_CREATED)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)

from rest_framework import status
from rest_framework.response import Response

from .serializers import *

class RegisterUserView(APIView):
    def post(self, request, *args, **kwargs):
        # Request data ko serializer ke paas bhejenge
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            # Agar data valid hai toh user create karenge
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LogoutView(APIView):
    # permission_classes = [IsAuthenticated]  # Ensure user is authenticated

    def post(self, request, *args,**kwargs):
        response_data = {
            "status": "success",
            "message": "Logged out successfully",
            "status_code": 200
        }
        username = request.data.get('username')
        password=request.data.get('password')
        # user =authenticate(username = username,password = password)
        # if user:
        #     refresh  = RefreshToken.for_user(user)
        #     return Response({
        #         'refresh':str(refresh),
        #         'access':str(refresh.access_token),
        #     },status=status.HTTP_200_OK)
        # # return Response ({'error':"invalid credentials"},status=status.HTTP_401_UNAUTHORIZED)
        
        return Response(response_data, status=status.HTTP_200_OK)
    
class LogoutView(APIView):
    # permission_classes = [IsAuthenticated]

    def post(self, request):
            
            return Response({
                "status": "success",
                "message": "Logged out successfully",
                "status_code": 200
            }, status=status.HTTP_200_OK)
        
    status=status.HTTP_400_BAD_REQUEST

class verfiyEmailView(APIView):
    def get(self, request):
        verifaction_Token = request.query_params.get('token',None)

        if not verifaction_Token:
            return Response(
                {"status": "error", "message": "Verification token is missing", "status_code": 400},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            user = User.objects.get(verification_token=verifaction_Token)
        except ObjectDoesNotExist:
            return Response(
                {"status": "error", "message": "Invalid or expired token", "status_code": 404},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # If user is found, verify the email
        user.email_verified = True
        user.save()
        
        return Response(
            {"status": "success", "message": "Email verified successfully", "status_code": 200},
            status=status.HTTP_200_OK
        )
        