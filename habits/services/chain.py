from datetime import date

from habits.models import ChainOrderMode, Habit, HabitLog


def can_complete_habit_in_chain(habit: Habit, event_date: date) -> bool:
    if habit.chain_order_mode != ChainOrderMode.STRICT or not habit.parent_habit_id:
        return True
    return HabitLog.objects.filter(
        habit_id=habit.parent_habit_id,
        event_date=event_date,
        is_completed=True,
    ).exists()
