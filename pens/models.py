from django.db import models
from django.urls import reverse


class Pen(models.Model):
    COLOR_CHOICES = [
        ('blue', 'Синяя'),
        ('black', 'Черная'),
        ('red', 'Красная'),
        ('green', 'Зеленая'),
        ('multicolor', 'Цветная'),
    ]

    TYPE_CHOICES = [
        ('ballpoint', 'Шариковая'),
        ('gel', 'Гелевая'),
        ('fountain', 'Перьевая'),
        ('rollerball', 'Роллер'),
    ]

    # Основные характеристики
    name = models.CharField(max_length=200, verbose_name='Название модели')
    brand = models.CharField(
        max_length=100,
        verbose_name='Производитель/Бренд',
        default='Unknown'
    )
    description = models.TextField(verbose_name='Описание')

    # Технические характеристики
    color = models.CharField(
        max_length=20,
        choices=COLOR_CHOICES,
        verbose_name='Цвет чернил'
    )
    pen_type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        verbose_name='Тип ручки'
    )

    # Внешний вид
    image = models.ImageField(
        upload_to='pens/',
        blank=True,
        null=True,
        verbose_name='Изображение'
    )

    # Дополнительные поля
    created_at = models.DateTimeField(auto_now_add=True)
    views_count = models.IntegerField(
        default=0,
        verbose_name='Количество просмотров'
    )

    def __str__(self):
        return f"{self.brand} {self.name}"

    def get_absolute_url(self):
        return reverse('pen_detail', args=[str(self.id)])

    def display_name(self):
        """Полное название для отображения"""
        return f"{self.brand} - {self.name}"

    def increment_views(self):
        """Увеличивает счетчик просмотров на 1"""
        self.views_count += 1
        self.save(update_fields=['views_count'])

    class Meta:
        verbose_name = 'Ручка'
        verbose_name_plural = 'Ручки'
        ordering = ['brand', 'name']