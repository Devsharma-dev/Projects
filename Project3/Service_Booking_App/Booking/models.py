from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Subcategories(models.Model):
    subcategory_id = models.CharField(max_length=40)
    category_id = models.CharField(max_length=50)
    Subcategory_name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.Subcategory_name
    
    

class categories(models.Model):
    category_id = models.CharField(max_length=50)
    category_name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at  = models.DateTimeField(auto_now_add=True)
    description = models.TextField()

    def __str__(self):
        return self.category_name
    
from django.db import models

USER_ROLE = [
    ("Admin", "Admin"),
    ("Service provider", "Service Provider"),
    ("Customers", "Customers")
]

class register(models.Model):
    user_id = models.CharField( max_length=36,unique=True)
    username = models.CharField(max_length=50, unique=True)
    mobile = models.CharField(max_length=13, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=USER_ROLE)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username


