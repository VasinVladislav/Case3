# Этот файл отвечает за обработку формы, валидацию (проверку на пустоту), сохранение в базу данных и отображение приветствия
from django.shortcuts import render

from .models import UserName

def index(request):
    # Инициализируем переменные по умолчанию
    greeting_message = None
    error_message = None

    # Проверяем, если пользователь отправил форму (метод POST)
    if request.method == 'POST':
        # Получаем имя из поля формы 'user_name' и убираем лишние пробелы по краям
        name_input = request.POST.get('user_name', '').strip()

        # Защита от ошибок: проверяем, не пустое ли поле
        if name_input:
            # Создаем и сохраняем новую запись в базу данных
            new_name = UserName.objects.create(name=name_input)
            
            # Формируем персонализированное приветствие
            greeting_message = f"Привет, {new_name.name}! Добро пожаловать на сайт!"
        else:
            # Если поле оказалось пустым, формируем ошибку
            error_message = "Ошибка: Имя не может быть пустым. Пожалуйста, введите ваше имя."

    # Передаем данные в HTML-шаблон для отображения
    context = {
        'greeting_message': greeting_message,
        'error_message': error_message
    }
    
    # Отрендерить (собрать) страницу index.html с нашими данными
    return render(request, 'greeting_app/index.html', context)
