import uuid
from django.db import models
from django_ckeditor_5.fields import CKEditor5Field

# Create your models here.

class Topic(models.Model):
    TOPIC_CHOICES = {
        'anime': 'Anime',
        'arts': 'Arts',
        'books': 'Books',
        'chess': 'Chess',
        'coding': 'Coding',
        'computer-science': 'Computer Science',
        'culture': 'Culture',
        'economics': 'Economics',
        'education': 'Education',
        'engineering': 'Engineering',
        'food': 'Food',
        'game': 'Game',
        'history': 'History',
        'hobby': 'Hobby',
        'literature': 'Literature',
        'manga': 'Manga',
        'mathematics': 'Mathematics',
        'music': 'Music',
        'personal': 'Personal',
        'philosophy': 'Philosophy',
        'photography': 'Photography',
        'politics': 'Politics',
        'productivity': 'Productivity',
        'psychology': 'Psychology',
        'sciences': 'Sciences',
        'sports': 'Sports',
        'technology': 'Technology',
        'traveling': 'Traveling',
    }

    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Post(models.Model):
    CREATED_BY_CHOICES = [
        ('author', 'Author'),
        ('guest', 'Guest'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.CharField(max_length=20, choices=CREATED_BY_CHOICES, default='author')
    content = CKEditor5Field(config_name='default')
    thumbnail = models.ImageField(upload_to='media/img/', blank=True, null=True)
    topics = models.ManyToManyField(Topic, related_name='posts')

    def __str__(self):
        return self.title
