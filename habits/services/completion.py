from django.utils import timezone

from habits.models import Habit, HabitLog

from .schedule import calculate_next_after_completion


def toggle_habit_today(habit: Habit) -> dict:
    today = timezone.localdate()
    log = HabitLog.objects.filter(habit=habit, event_date=today).first()
    if log:
        log.is_completed = not log.is_completed
        log.save(update_fields=['is_completed'])
    else:
        log = HabitLog.objects.create(
            habit=habit,
            event_date=today,
            is_completed=True,
        )
    next_run = calculate_next_after_completion(habit, timezone.localtime()) if log.is_completed else None
    return {
        'habit_id': habit.id,
        'is_completed': log.is_completed,
        'next_run': next_run.isoformat() if next_run else None,
    }
