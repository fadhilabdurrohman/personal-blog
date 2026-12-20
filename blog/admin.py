from django.contrib import admin
from .models import Post, Topic

# Register your models here.

admin.site.register(Topic)
admin.site.register(Post)
