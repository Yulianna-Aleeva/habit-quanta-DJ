from django.db import models


class ScheduleType(models.TextChoices):
    DAILY = 'daily', 'Ежедневно'
    WEEKDAYS = 'weekdays', 'По дням недели'
    AFTER_COMPLETION = 'after_completion', 'После выполнения'
    QUOTA = 'quota', 'Квота за период'
    CYCLE = 'cycle', 'Чередующийся цикл'


class RepeatUnit(models.TextChoices):
    HOURS = 'hours', 'Часы'
    DAYS = 'days', 'Дни'
    WEEKS = 'weeks', 'Недели'
    MONTHS = 'months', 'Месяцы'
    YEARS = 'years', 'Годы'


class QuotaPeriod(models.TextChoices):
    HOURS = 'hours', 'За несколько часов'
    DAY = 'day', 'В течение дня'
    WEEK = 'week', 'В неделю'
    MONTH = 'month', 'В месяц'


class EditScope(models.TextChoices):
    ONLY_THIS = 'only_this', 'Только это событие'
    THIS_AND_FUTURE = 'this_and_future', 'Это и будущие'
    ALL = 'all', 'Все события'
