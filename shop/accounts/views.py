from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework import status
from rest_framework.response import Response
from .serializers import CustomerSerializer,LoginSerializer
from rest_framework_simplejwt.tokens import AccessToken
from django.contrib.auth import authenticate

class CustomerViewset(viewsets.ViewSet):

    @action(methods=['post'],detail=False)
    def register(self,request):
        serializer = CustomerSerializer(data=request.data)

        if serializer.is_valid():
            customer = serializer.save()
            token = AccessToken.for_user(customer)
            return Response({'access_token':str(token)},status=status.HTTP_201_CREATED)

        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    @action(methods=['post'],detail=False)
    def login(self,request):
        serializer = LoginSerializer(data= request.data)

        if serializer.is_valid():
            email = serializer.validated_data['email']
            password = serializer.validated_data['password']
            user = authenticate(email=email,password=password)
            if user:
                token = AccessToken.for_user(user)
                return Response({'access_token':str(token)},status=status.HTTP_200_OK)
            return Response({'Error':'Invalid Credentials'},status=status.HTTP_401_UNAUTHORIZED)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)