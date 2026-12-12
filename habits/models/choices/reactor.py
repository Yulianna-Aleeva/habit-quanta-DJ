from django.db import models


class ReactorKind(models.TextChoices):
    CHAIN = 'chain', 'Цепная реакция'
    PRECESSION = 'precession', 'Прецессия'
    HALF_LIFE = 'half_life', 'Период полураспада'
    BOILING_POINT = 'boiling_point', 'Точка кипения'


class ChainOrderMode(models.TextChoices):
    FREE = 'free', 'Свободный порядок'
    STRICT = 'strict', 'Строго по шагам'
