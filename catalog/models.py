from django.db import models


class Product(models.Model):
    name = models.CharField(
        max_length=100, verbose_name="Имя продукта", help_text="Введите имя продукта"
    )
    description = models.TextField(
        verbose_name="Описание предмета", help_text="Опишите предмет"
    )
    image = models.ImageField(
        upload_to="products/photo/",
        blank=True,
        null=True,
        verbose_name="Изображение",
        help_text="Загрузите изображение",
    )
    category = models.ForeignKey(
        to="Category",
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="products",
        verbose_name="Категория",
        help_text="Введите категорию продукта",
    )
    price = models.IntegerField(
        verbose_name="Цена", default=0, help_text="Введите цену на продукт"
    )
    create_at = models.DateField(verbose_name="Дата создания")
    updated_at = models.DateField(verbose_name="Дата последнего изменения")

    def __str__(self):
        return f"{self.name}"

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"


class Category(models.Model):
    name = models.CharField(
        max_length=100, verbose_name="Категория", help_text="Введите категорию продукта"
    )
    description = models.TextField(
        verbose_name="Описание категории", help_text="Опишите категорию"
    )

    def __str__(self):
        return f"{self.name}"

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Contact(models.Model):
    city = models.CharField(max_length=100, verbose_name="Город")
    phone = models.CharField(max_length=30, verbose_name="Телефон")
    email = models.EmailField(verbose_name="Email")

    def __str__(self):
        return f"{self.city}"

    class Meta:
        verbose_name = "Контакт"
        verbose_name_plural = "Контакты"
