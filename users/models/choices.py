from django.db import models


class AvatarPreset(models.TextChoices):
    LIGHT_PULSE = 'light_pulse', 'Светлый импульс'
    DARK_ORBIT = 'dark_orbit', 'Тёмная орбита'
    GOLDEN_WING = 'golden_wing', 'Золотое крыло'
    CORE_SPHERE = 'core_sphere', 'Сфера ядра'


class CalendarLayout(models.TextChoices):
    TOP_ONLY = 'top_only', 'Только сверху'
    SPLIT = 'split', 'Сверху и снизу'
    BOTTOM_ONLY = 'bottom_only', 'Только снизу'
