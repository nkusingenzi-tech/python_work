from django.contrib import admin
from .models import Course, Post, Tag, profile

admin.site.register(profile)
admin.site.register(Post)
admin.site.register(Course)
admin.site.register(Tag)
