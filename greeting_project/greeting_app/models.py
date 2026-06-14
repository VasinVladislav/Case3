# Здесь мы создаем таблицу для хранения имен в базе данных
from django.db import models

# Создаем модель (таблицу в БД) для хранения имен
class UserName(models.Model):
    # Поле name для хранения строки (максимум 100 символов)
    name = models.CharField(max_length=100, verbose_name="Имя пользователя")

    # Метод для красивого отображения объекта в админке или логах
    def __str__(self):
        return self.name
