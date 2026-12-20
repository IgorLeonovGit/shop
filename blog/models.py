from django.db import models


class Post(models.Model):
    title = models.CharField(
        max_length=200,
        verbose_name="Заголовок",
    )
    content = models.TextField(
        verbose_name="Текст поста",
        help_text="Напишите пост",
    )
    date = models.DateField(
        auto_now_add=True,
        verbose_name="Дата создания",
    )
    preview = models.ImageField(
        upload_to="blog/images/",
        blank=True,
        null=True,
        verbose_name="Изображение",
        help_text="Загрузите изображение",
    )
    is_published = models.BooleanField(
        default=True,
        verbose_name="Опубликовано",
    )
    views_count = models.IntegerField(
        default=0,
        verbose_name="просмотры",
    )
    slug = models.CharField(
        max_length=200,
        verbose_name="slug",
        null=True,
        blank=True,
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'пост'
        verbose_name_plural = 'посты'
