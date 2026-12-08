from django.contrib import admin
from .models import Course, Post, profile

admin.site.register(profile)
admin.site.register(Post)
admin.site.register(Course)
