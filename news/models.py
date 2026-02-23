"""Описание моделей приложения NewsPortal.news"""

from django.db import models
from django.contrib.auth.models import User  # Импорт встроенной модели User


class Author(models.Model):  # Модель Автор
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    rating = models.IntegerField(default=0)

    def update_rating(self):  # Метод, обновляющий совокупный рейтинг Автора
        posts_rating = 0  # Совокупный рейтинг Публикаций Автора
        for i in self.post_set.all():
            posts_rating += i.rating * 3
        comments_rating = 0  # Совокупный рейтинг Комментариев Автора
        for i in self.user.comment_set.all():
            comments_rating += i.rating
        posts_comments_rating = 0  # Совокупный рейтинг Комментариев к Публикациям Автора
        for i in self.post_set.all():
            for j in i.comment_set.all():
                posts_comments_rating += j.rating
        self.rating = posts_rating + comments_rating + posts_comments_rating  # Совокупный рейтинг Автора
        self.save()


class Category(models.Model):  # Модель Категория
    category_name = models.CharField(unique=True)


class Post(models.Model):  # Модель Публикация
    # Описание типов Публикации (Статья / Новость)
    article = 'AR'
    news = 'NE'

    POST_TYPES = [
        (article, 'Статья'),
        (news, 'Новость')
    ]

    author = models.ForeignKey('Author', on_delete=models.SET_NULL, null=True)
    post_type = models.CharField(max_length=2, choices=POST_TYPES)
    time_published = models.DateTimeField(auto_now_add=True)
    categories = models.ManyToManyField('Category', through='PostCategory')
    title = models.CharField(blank=True)
    text = models.TextField(blank=True)
    rating = models.IntegerField(default=0)

    def like(self):  # Метод увеличения рейтинга Публикации
        self.rating += 1
        self.save()

    def dislike(self):  # Метод уменьшения рейтинга Публикации
        self.rating -= 1
        self.save()

    def preview(self) -> str:  # Метод предварительного просмотра Публикации
        return f'{self.text[:124]}...'


class PostCategory(models.Model):  # Модель Публикация-Категория (связь многие ко многим)
    post = models.ForeignKey('Post', on_delete=models.CASCADE)
    category = models.ForeignKey('Category', on_delete=models.CASCADE)


class Comment(models.Model):  # Модель Комментарий
    post = models.ForeignKey('Post', on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    text = models.TextField(blank=True)
    time_published = models.DateTimeField(auto_now_add=True)
    rating = models.IntegerField(default=0)

    def like(self):  # Метод увеличения рейтинга Комментария
        self.rating += 1
        self.save()

    def dislike(self):  # Метод уменьшения рейтинга Комментария
        self.rating -= 1
        self.save()
