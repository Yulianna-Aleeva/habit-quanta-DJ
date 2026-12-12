from django.db import models


class ResonanceStatus(models.TextChoices):
    IN_PROGRESS = 'in_progress', 'В работе'
