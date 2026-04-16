from django.db import models

# Create your models here.

courses_choises = (
    ('Основы веб-дизайна', 'Основы веб-дизайна'),
    ('Основы алгоритмизации и программирования', 'Основы алгоритмизации и программирования'),
    ('Основы проектирования баз данных', 'Основы проектирования баз данных')
)

payment_choises = (
    ('Наличные', 'Наличные'),
    ("Перевод по номеру телефона", "Перевод по номеру телефона")
)

status_choises = (
    ('Новая', "Новая"),
    ('Идет обучение', "Идет обучение"),
    ('Обучение завершено', "Обучение завершено"),
)

class Zayavki(models.Model):
    course = models.CharField(max_length=50, verbose_name="Выбранный курс", choices=courses_choises)
    payment_type = models.CharField(max_length=30, verbose_name="Тип оплаты", choices=payment_choises)
    date = models.DateField(verbose_name="Дата начала обучение")
    status = models.CharField(max_length=30, verbose_name="Статус заявки", default="Новая", choices=status_choises)

    def __str__(self):
        return self.course + " | " + self.status