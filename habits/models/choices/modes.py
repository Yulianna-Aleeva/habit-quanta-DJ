from django.db import models


class HabitMode(models.TextChoices):
    IMPULSE = 'impulse', 'Импульс'
    REACTOR = 'reactor', 'Реактор'
    RESONANCE = 'resonance', 'Резонанс'


class ModeStatus(models.TextChoices):
    ACTIVE = 'active', 'Активен'
    IN_PROGRESS = 'in_progress', 'В работе'


MODE_STATUS_MAP = {
    HabitMode.IMPULSE: ModeStatus.ACTIVE,
    HabitMode.REACTOR: ModeStatus.ACTIVE,
    HabitMode.RESONANCE: ModeStatus.IN_PROGRESS,
}
