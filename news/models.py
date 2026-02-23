from django.db import models
from django.contrib.auth.models import User


class Author(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    rating = models.IntegerField(default=0)

    def update_rating(self):
        posts_rating = 0
        for i in self.post_set.all():
            posts_rating += i.rating * 3
        comments_rating = 0
        for i in self.user.comment_set.all():
            comments_rating += i.rating
        posts_comments_rating = 0
        for i in self.post_set.all():
            for j in i.comment_set.all():
                posts_comments_rating += j.rating
        self.rating = posts_rating + comments_rating + posts_comments_rating
        self.save()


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

    def like(self):
        self.rating += 1
        self.save()

    def dislike(self):
        self.rating -= 1
        self.save()

    def preview(self):
        return f'{self.text[:124]}...'


class PostCategory(models.Model):
    post = models.ForeignKey('Post', on_delete=models.CASCADE)
    category = models.ForeignKey('Category', on_delete=models.CASCADE)


class Comment(models.Model):
    post = models.ForeignKey('Post', on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(blank=True)
    time_published = models.DateTimeField(auto_now_add=True)
    rating = models.IntegerField(default=0)

    def like(self):
        self.rating += 1
        self.save()

    def dislike(self):
        self.rating -= 1
        self.save()
