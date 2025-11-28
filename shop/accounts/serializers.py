from rest_framework import serializers
from .models import Customer

class CustomerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model=Customer
        fields = ('email','password')
    
    #It Is Used To Handle Password As a Hashed
    def create(self,validated_data):
        customer = Customer(email = validated_data['email'],)
        customer.set_password(validated_data['password'])
        customer.save()
        return customer

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()