from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models

from .choices import AvatarPreset, CalendarLayout
from .manager import UserManager


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField('Email', unique=True)
    avatar = models.ImageField('Своё фото', upload_to='avatars/', blank=True, null=True)
    avatar_preset = models.CharField(
        'Готовый аватар',
        max_length=32,
        choices=AvatarPreset.choices,
        default=AvatarPreset.LIGHT_PULSE,
    )
    app_pin_hash = models.CharField('Хэш общего PIN', max_length=128, blank=True)
    impulse_pin_hash = models.CharField('Хэш PIN режима Импульс', max_length=128, blank=True)
    calendar_layout = models.CharField(
        'Раскладка календаря',
        max_length=16,
        choices=CalendarLayout.choices,
        default=CalendarLayout.SPLIT,
    )
    calendar_top_limit = models.PositiveSmallIntegerField('Лимит карточек сверху', default=3)
    is_active = models.BooleanField('Активен', default=True)
    is_staff = models.BooleanField('Доступ в админку', default=False)
    created_at = models.DateTimeField('Дата регистрации', auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.email
