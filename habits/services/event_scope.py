from datetime import date

from django.db import transaction

from habits.models import EditScope, Habit, HabitLog


@transaction.atomic
def update_habit_event(
        habit: Habit,
        event_date: date,
        scope: str,
        log_updates: dict | None = None,
        habit_updates: dict | None = None,
) -> dict:
    log_updates = log_updates or {}
    habit_updates = habit_updates or {}

    if scope == EditScope.ONLY_THIS:
        log, _ = HabitLog.objects.update_or_create(
            habit=habit,
            event_date=event_date,
            defaults={**log_updates, 'edit_scope': EditScope.ONLY_THIS},
        )
        return {'scope': scope, 'log_id': log.id}

    if habit_updates:
        for field, value in habit_updates.items():
            setattr(habit, field, value)
        habit.save(update_fields=list(habit_updates.keys()))

    target_logs = habit.logs.filter(
        event_date__gte=event_date) if scope == EditScope.THIS_AND_FUTURE else habit.logs.all()
    if log_updates:
        target_logs.update(**log_updates, edit_scope=scope)

    return {'scope': scope, 'habit_id': habit.id}


@transaction.atomic
def delete_habit_event(habit: Habit, event_date: date, scope: str) -> dict:
    if scope == EditScope.ONLY_THIS:
        deleted, _ = habit.logs.filter(event_date=event_date).delete()
        return {'scope': scope, 'deleted': deleted}

    if scope == EditScope.THIS_AND_FUTURE:
        deleted, _ = habit.logs.filter(event_date__gte=event_date).delete()
        habit.is_active = False
        habit.save(update_fields=['is_active'])
        return {'scope': scope, 'deleted': deleted}

    deleted, _ = habit.logs.all().delete()
    habit.delete()
    return {'scope': scope, 'deleted': deleted}
