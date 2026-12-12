from datetime import date

from habits.models import Habit


def get_countdown_progress(habit: Habit, today: date, completed_count: int = 0) -> dict | None:
    if habit.countdown_target_count is None and habit.countdown_target_date is None:
        return None
    remaining_count = (
        max(habit.countdown_target_count - completed_count, 0)
        if habit.countdown_target_count is not None
        else None
    )
    remaining_days = (
        max((habit.countdown_target_date - today).days, 0)
        if habit.countdown_target_date is not None
        else None
    )
    return {
        'remaining_count': remaining_count,
        'remaining_days': remaining_days,
        'is_finished': remaining_count == 0 or remaining_days == 0,
    }
