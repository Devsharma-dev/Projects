from rest_framework import serializers
from django.contrib.auth.models import User
from .models import *

from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        # Generate token after creating user
        # tokens = create_jwt_token(user)
        return user
    

from django.contrib.auth.models import User
from rest_framework import serializers


from rest_framework import serializers

class categories_serializers(serializers.ModelSerializer):
    class Meta:
        model =categories
        fields = ['category_id','category_name','created_at','update_at','description']
        
        def insert_category(self,validated_data):
            user = User.objects.create_user(
                category_id = validated_data['category_id'],
                category_name=validated_data['category_name'],
                created_at=validated_data['created_at'],
                update_at=validated_data['update_at'],
                description=validated_data['description']
            )
            return user
        
class Subcategories_serializers(serializers.ModelSerializer):
    class Meta:
        model =Subcategories
        fields = ['subcategory_id','category_id','Subcategory_name','created_at','update_at']

        def insert_subcategory(self,validated_data):
            user = User.objects.create_user(
                subcategory_id = validated_data['subcategory_id'],
                category_id=validated_data['category_id'],
                Subcategory_name=validated_data['Subcategory_name'],
                created_at=validated_data['created_at'],
                update_at=validated_data['update_at']
                
            )
            return user
        
        


from rest_framework import serializers
from .models import *
from django.contrib.auth.hashers import make_password

class registerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = register
        fields = ('user_id', 'username', 'mobile', 'email', 'password', 'role', 'created_at', 'update_at')

    def create(self, validated_data):
        # Password ko securely hash karna
        validated_data['password'] = make_password(validated_data['password'])
        return register.objects.create(**validated_data)


