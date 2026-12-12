from django.db import models


class ImpulsePrivacy(models.TextChoices):
    OPEN = 'open', 'Открытый'
    PIN_LOCKED = 'pin_locked', 'Под PIN-кодом'
