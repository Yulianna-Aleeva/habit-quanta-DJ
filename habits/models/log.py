import uuid

from django.db import models

from .choices import EditScope, MarkerType
from .habit import Habit


class HabitLog(models.Model):
    uid = models.UUIDField('UID для архива', default=uuid.uuid4, unique=True, editable=False)
    habit = models.ForeignKey(
        Habit,
        on_delete=models.CASCADE,
        related_name='logs',
        verbose_name='Привычка',
    )
    event_date = models.DateField('Дата события')
    actual_start = models.TimeField('Фактическое начало', null=True, blank=True)
    actual_end = models.TimeField('Фактическое окончание', null=True, blank=True)
    actual_duration_seconds = models.PositiveIntegerField('Фактическая длительность (сек)', null=True, blank=True)
    completed_quantity = models.DecimalField(
        'Выполненное количество',
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )
    marker = models.CharField('Умная отметка', max_length=24, choices=MarkerType.choices, blank=True)
    edit_scope = models.CharField(
        'Область изменения',
        max_length=24,
        choices=EditScope.choices,
        default=EditScope.ONLY_THIS,
    )
    is_completed = models.BooleanField('Выполнено', default=True)
    completed_at = models.DateTimeField('Отмечено в', auto_now_add=True)
    note = models.TextField('Заметка', blank=True)

    class Meta:
        verbose_name = 'Запись выполнения'
        verbose_name_plural = 'Записи выполнения'
        ordering = ['-event_date', '-completed_at']
        indexes = [
            models.Index(fields=['habit', 'event_date']),
        ]

    def __str__(self):
        return f'{self.habit.title} — {self.event_date}'
