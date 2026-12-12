from django.db import models


class MarkerType(models.TextChoices):
    CORE = 'core', 'Ядро'
    INERTIA = 'inertia', 'Инерция'
    FLUCTUATION = 'fluctuation', 'Флуктуация'
    QUANTUM_LEAP = 'quantum_leap', 'Квантовый скачок'
