from django.contrib import admin

# Register your models here.
from .models import *


class categories_admin(admin.ModelAdmin):
    list_display = ['category_id','category_name','created_at','update_at','description']
admin.site.register(categories,categories_admin)

class Subcategories_admin(admin.ModelAdmin):
    list_display = ['subcategory_id','category_id','Subcategory_name','created_at','update_at']
admin.site.register(Subcategories,Subcategories_admin)


class register_admin(admin.ModelAdmin):
    list_display = ['user_id','username','mobile','email','password','role','created_at','update_at']
admin.site.register(register,register_admin)
