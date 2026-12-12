from django.contrib.auth.hashers import check_password, make_password

from users.models import User


def set_pin(user: User, field_name: str, raw_pin: str) -> None:
    if field_name not in ('app_pin_hash', 'impulse_pin_hash'):
        raise ValueError('Неизвестное поле PIN-кода.')
    hashed = make_password(raw_pin) if raw_pin else ''
    setattr(user, field_name, hashed)
    user.save(update_fields=[field_name])


def verify_pin(user: User, field_name: str, raw_pin: str) -> bool:
    if field_name not in ('app_pin_hash', 'impulse_pin_hash'):
        raise ValueError('Неизвестное поле PIN-кода.')
    stored = getattr(user, field_name)
    if not stored:
        return True
    return check_password(raw_pin, stored)
