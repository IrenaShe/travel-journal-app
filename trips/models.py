# trips/models.py

from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Trip(models.Model):
    # Оценки, которые будет давать пользователь
    RATING_CHOICES = [
        (1, '1 - Очень низкая'),
        (2, '2 - Ниже среднего'),
        (3, '3 - Средняя'),
        (4, '4 - Выше среднего'),
        (5, '5 - Отличная'),
    ]

    # Основная информация
    title = models.CharField(max_length=200, verbose_name="Название путешествия")
    description = models.TextField(verbose_name="Описание впечатлений")
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор записи")
    created_at = models.DateTimeField(auto_now_add=True)
    is_public = models.BooleanField(default=True, verbose_name="Показать другим пользователям")

    # 1. Изображение мест (Требует установки Pillow)
    image = models.ImageField(upload_to='trip_images/', verbose_name="Изображение места", null=True, blank=True)

    # 2. Стоимость путешествия
    cost_total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name="Общая стоимость")

    # 3. Оценка безопасности
    safety_rating = models.IntegerField(choices=RATING_CHOICES, default=5, verbose_name="Оценка безопасности")

    # Дополнительная функция: Местоположение 
    location_name = models.CharField(max_length=150, verbose_name="Местоположение (Город/Страна)")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        # Будет использоваться для перенаправления после создания/редактирования
        return reverse('trips:trip_detail', kwargs={'pk': self.pk})