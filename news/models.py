from django.db import models
from django.contrib.auth.models import User


class Author(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    rating = models.IntegerField(default=0)


class Category(models.Model):
    category_name = models.CharField(unique=True)


class Post(models.Model):
    article = 'AR'
    news = 'NE'

    POST_CATEGORIES = [
        (article, 'Статья'),
        (news, 'Новость')
    ]

    author = models.ForeignKey('Author', on_delete=models.SET_NULL, null=True)
    post_category = models.CharField(max_length=2, choices=POST_CATEGORIES)
    time_published = models.DateTimeField(auto_now_add=True)
    categories = models.ManyToManyField('Category', through='PostCategory')
    title = models.CharField(blank=True)
    text = models.TextField(blank=True)
    rating = models.IntegerField(default=0)


class PostCategory(models.Model):
    post = models.ForeignKey('Post', on_delete=models.CASCADE)
    category = models.ForeignKey('Category', on_delete=models.CASCADE)

class Comment(models.Model):
    post = models.ForeignKey('Post', on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(blank=True)
    time_published = models.DateTimeField(auto_now_add=True)
    rating = models.IntegerField(default=0)
