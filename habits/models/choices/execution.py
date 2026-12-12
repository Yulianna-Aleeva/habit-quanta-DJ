from django.db import models


class ExecutionType(models.TextChoices):
    BOOLEAN = 'boolean', 'Да / Нет'
    QUANTITY = 'quantity', 'Количество'
    DURATION = 'duration', 'Длительность'
    CHECKLIST = 'checklist', 'Чек-лист шагов'
    AVOIDANCE = 'avoidance', 'Воздержание'
