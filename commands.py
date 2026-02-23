from news.models import *  # Импорт моделей

#Создание Пользователей
user1 = User.objects.create_user('Иванов Иван Иванович')
user2 = User.objects.create_user('Петров Пётр Петрович')

#Создание Авторов
author1 = Author.objects.create(user = user1)
author2 = Author.objects.create(user = user2)

#Создание Категорий
category_sport = Category.objects.create(category_name = 'Спорт')
category_politics = Category.objects.create(category_name = 'Политика')
category_education = Category.objects.create(category_name = 'Образование')
category_animals = Category.objects.create(category_name = 'Животные')

#Создание Публикаций
post1 = Post.objects.create(author = author1, post_type = Post.article, title = 'Московскому зоопарку 162 года.', text = 'Сегодня Московский зоопарк отмечает День Рождения! 162 года. Сто шестьдесят два. Уже более полутора веков по нашим дорожкам ходят энтузиасты: зоологи, ветврачи, научные сотрудники, методисты – и многие другие, чья жизнь посвящена заботе о животных.')
post2 = Post.objects.create(author = author2, post_type = Post.news, title = 'Президент посетил Московский зоопарк.', text = 'Президент нашей страны сегодня посетил Московский зоопарк и пообщался с сотрудниками.')
post3 = Post.objects.create(author = author1, post_type = Post.article, title = 'Забег в пользу животных.', text = 'Сегодня в Москве прошёл благотворительный марафон, организованный Московским зоопарком. Цель забега - привлечь внимание общественности к вопросу защиты редких видов животных.')

#Присвоение Категорий Публикациям
post1.categories.add(category_animals)
post1.categories.add(category_education)
post2.categories.add(category_politics)
post3.categories.add(category_sport)

#Создание Комментариев
comment1 = Comment.objects.create(post = post1, user = user2, text = 'Здорово. Поздравляем зоопарк с днём рождения.')
comment2 = Comment.objects.create(post = post1, user = user1, text = 'Спасибо за поздравления.')
comment3 = Comment.objects.create(post = post2, user = user1, text = 'Зоопарк благодарен президенту за проявленное внимание.')
comment4 = Comment.objects.create(post = post3, user = user2, text = 'Участвовал сегодня в забеге. Было весело.')

#Установка рейтинга
post1.like()
post1.like()
post1.like()
post1.dislike()
post2.like()
post3.like()
comment1.like()
comment1.like()
comment2.like()
comment4.dislike()

#Обновление рейтинга Авторов
author1.update_rating()
author2.update_rating()

#Поиск лучшего Автора
best_author = Author.objects.all().order_by('-rating').first()
print(f'''Имя лучшего автора: {best_author.user.username}
Его рейтинг: {best_author.rating}''')

#Поиск лучшей Публикации
best_post = Post.objects.all().order_by('-rating').first()
print(f'''Лучшая публикация:
Дата добавления: {best_post.time_published.strftime('%Y-%m-%d %H:%M:%S')}
Имя автора: {best_post.author.user.username}
Рейтинг: {best_post.rating}
Заголовок публикации: {best_post.title}
Превью: {best_post.preview()}\n''')
print('Комментарии:')
for i in best_post.comment_set.all():
    print(f'''{i.pk}. {i.time_published.strftime('%Y-%m-%d %H:%M:%S')} {i.user} {i.rating}''')
    print(f'''    {i.text}''')
