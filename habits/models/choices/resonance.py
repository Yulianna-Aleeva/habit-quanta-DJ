from django.db import models


class ResonanceStatus(models.TextChoices):
    WAITING = 'waiting', 'Ожидание'
    IN_PROGRESS = 'in_progress', 'В процессе'
    FULL = 'full', 'Полный резонанс'
