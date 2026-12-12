from habits.models import Habit, MarkerType
from habits.models.phrases import (
    CORE_REMINDER_PHRASES,
    FLUCTUATION_PHRASES,
    INERTIA_BONUS_PHRASES,
    QUANTUM_LEAP_PHRASES,
    REWARD_RECOVERY_PHRASES,
)


def pick_habit_phrase(
    habit: Habit,
    streak: int = 0,
    last_marker: str = '',
    missed_yesterday: bool = False,
) -> str:
    if last_marker == MarkerType.QUANTUM_LEAP:
        return QUANTUM_LEAP_PHRASES[habit.id % len(QUANTUM_LEAP_PHRASES)]
    if last_marker == MarkerType.FLUCTUATION:
        return FLUCTUATION_PHRASES[habit.id % len(FLUCTUATION_PHRASES)]
    if missed_yesterday and habit.reward_title:
        return REWARD_RECOVERY_PHRASES[habit.id % len(REWARD_RECOVERY_PHRASES)]
    if streak >= 5:
        return INERTIA_BONUS_PHRASES[habit.id % len(INERTIA_BONUS_PHRASES)]
    if habit.is_core:
        return CORE_REMINDER_PHRASES[habit.id % len(CORE_REMINDER_PHRASES)]
    return ''
