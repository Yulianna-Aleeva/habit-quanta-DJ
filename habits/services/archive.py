from datetime import date, time
from decimal import Decimal

from django.db import transaction

from habits.models import Habit, HabitLog

ARCHIVE_SCHEMA_VERSION = 1


def export_habit_data(habit: Habit) -> dict:
    logs = habit.logs.order_by('event_date', 'completed_at')
    return {
        'schema_version': ARCHIVE_SCHEMA_VERSION,
        'habit': {
            'uid': str(habit.uid),
            'title': habit.title,
            'mode': habit.mode,
        },
        'logs': [
            {
                'uid': str(log.uid),
                'event_date': log.event_date.isoformat(),
                'actual_start': log.actual_start.isoformat() if log.actual_start else None,
                'actual_end': log.actual_end.isoformat() if log.actual_end else None,
                'actual_duration_seconds': log.actual_duration_seconds,
                'completed_quantity': str(log.completed_quantity) if log.completed_quantity is not None else None,
                'marker': log.marker,
                'edit_scope': log.edit_scope,
                'is_completed': log.is_completed,
                'note': log.note,
            }
            for log in logs
        ],
    }


def _parse_time(value: str | None) -> time | None:
    return time.fromisoformat(value) if value else None


@transaction.atomic
def import_logs_into_habit(habit: Habit, payload: dict) -> int:
    if payload.get('schema_version') != ARCHIVE_SCHEMA_VERSION:
        raise ValueError('Неподдерживаемая версия архива.')
    imported = 0
    for item in payload.get('logs', []):
        defaults = {
            'event_date': date.fromisoformat(item['event_date']),
            'actual_start': _parse_time(item.get('actual_start')),
            'actual_end': _parse_time(item.get('actual_end')),
            'actual_duration_seconds': item.get('actual_duration_seconds'),
            'completed_quantity': (
                Decimal(item['completed_quantity']) if item.get('completed_quantity') is not None else None
            ),
            'marker': item.get('marker', ''),
            'edit_scope': item.get('edit_scope', 'only_this'),
            'is_completed': item.get('is_completed', True),
            'note': item.get('note', ''),
        }
        existing = HabitLog.objects.filter(habit=habit, uid=item['uid']).first()
        if not existing and HabitLog.objects.filter(uid=item['uid']).exists():
            existing = HabitLog.objects.filter(
                habit=habit,
                event_date=defaults['event_date'],
                note=defaults['note'],
            ).first()
        if existing:
            for field, value in defaults.items():
                setattr(existing, field, value)
            existing.save(update_fields=list(defaults.keys()))
            continue
        if HabitLog.objects.filter(uid=item['uid']).exists():
            HabitLog.objects.create(habit=habit, **defaults)
        else:
            HabitLog.objects.create(habit=habit, uid=item['uid'], **defaults)
        imported += 1
    return imported
