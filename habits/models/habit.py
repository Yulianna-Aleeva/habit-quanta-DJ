import uuid

from django.conf import settings
from django.db import models

from .choices import (
    ChainOrderMode,
    ExecutionType,
    HabitMode,
    ImpulsePrivacy,
    QuotaPeriod,
    ReactorKind,
    RepeatUnit,
    ScheduleType,
)


class Habit(models.Model):
    uid = models.UUIDField('UID для архива', default=uuid.uuid4, unique=True, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='habits',
        verbose_name='Пользователь',
    )
    parent_habit = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='chain_children',
        verbose_name='Предыдущая привычка в цепочке',
    )
    title = models.CharField('Название', max_length=160)
    description = models.TextField('Описание', blank=True)
    place = models.CharField('Место', max_length=120, blank=True)
    icon = models.CharField('Локальная иконка', max_length=120, blank=True)

    mode = models.CharField('Режим', max_length=24, choices=HabitMode.choices, default=HabitMode.IMPULSE)
    impulse_privacy = models.CharField(
        'Приватность Импульса',
        max_length=24,
        choices=ImpulsePrivacy.choices,
        default=ImpulsePrivacy.OPEN,
    )
    reactor_kind = models.CharField('Вид Реактора', max_length=24, choices=ReactorKind.choices, blank=True)
    chain_order_mode = models.CharField(
        'Порядок цепочки',
        max_length=16,
        choices=ChainOrderMode.choices,
        default=ChainOrderMode.FREE,
    )
    chain_position = models.PositiveSmallIntegerField('Позиция в цепочке', default=0)

    execution_type = models.CharField(
        'Тип выполнения',
        max_length=24,
        choices=ExecutionType.choices,
        default=ExecutionType.BOOLEAN,
    )
    target_quantity = models.DecimalField('Целевое количество', max_digits=10, decimal_places=2, null=True, blank=True)
    quantity_unit = models.CharField('Единица измерения', max_length=32, blank=True)
    duration_seconds = models.PositiveIntegerField('Длительность (сек)', null=True, blank=True)
    countdown_target_count = models.PositiveIntegerField('Цель обратного отсчёта (разы)', null=True, blank=True)
    countdown_target_date = models.DateField('Дата цели обратного отсчёта', null=True, blank=True)

    schedule_type = models.CharField(
        'Тип расписания',
        max_length=24,
        choices=ScheduleType.choices,
        default=ScheduleType.DAILY,
    )
    weekdays = models.JSONField('Дни недели (0-6)', default=list, blank=True)
    scheduled_start = models.TimeField('Плановое начало', null=True, blank=True)
    scheduled_end = models.TimeField('Плановое окончание', null=True, blank=True)
    repeat_interval = models.PositiveIntegerField('Интервал повтора', null=True, blank=True)
    repeat_unit = models.CharField('Единица повтора', max_length=16, choices=RepeatUnit.choices, blank=True)
    quota_count = models.PositiveSmallIntegerField('Квота (раз)', null=True, blank=True)
    quota_period = models.CharField('Период квоты', max_length=16, choices=QuotaPeriod.choices, blank=True)
    active_days = models.PositiveSmallIntegerField('Активных дней в цикле', null=True, blank=True)
    rest_days = models.PositiveSmallIntegerField('Дней отдыха в цикле', null=True, blank=True)
    cycle_start_date = models.DateField('Дата старта цикла', null=True, blank=True)
    quiet_start = models.TimeField('Тихое окно: начало', null=True, blank=True)
    quiet_end = models.TimeField('Тихое окно: конец', null=True, blank=True)

    is_core = models.BooleanField('Ядро дня', default=False)
    fluctuation_enabled = models.BooleanField('Флуктуация включена', default=True)
    reward_title = models.CharField('Награда', max_length=160, blank=True)
    reward_image = models.ImageField('Фото награды', upload_to='rewards/', blank=True, null=True)

    is_active = models.BooleanField('Активна', default=True)
    created_at = models.DateTimeField('Создана', auto_now_add=True)

    class Meta:
        verbose_name = 'Привычка'
        verbose_name_plural = 'Привычки'
        ordering = ['scheduled_start', 'chain_position', 'id']
        indexes = [
            models.Index(fields=['user', 'is_active', 'scheduled_start']),
        ]

    def __str__(self):
        return self.title
