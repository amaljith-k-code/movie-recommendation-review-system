from django.contrib import admin
from .models import Cinema, Comment, CustomUser

# Register your models here.
admin.site.register([Cinema, Comment, CustomUser])