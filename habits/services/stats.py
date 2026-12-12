from habits.models import Habit, MarkerType


def get_habit_stats(habit: Habit) -> dict:
    logs = list(habit.logs.order_by('-event_date', '-completed_at'))
    completed = 0
    fluctuations = 0
    quantum_leaps = 0
    total_duration_seconds = 0
    streak = 0
    streak_active = True

    for log in logs:
        if log.actual_duration_seconds:
            total_duration_seconds += log.actual_duration_seconds
        if log.marker == MarkerType.FLUCTUATION:
            fluctuations += 1
            continue
        if log.is_completed:
            completed += 1
            if log.marker == MarkerType.QUANTUM_LEAP:
                quantum_leaps += 1
            if streak_active:
                streak += 1
        else:
            streak_active = False

    return {
        'completed': completed,
        'fluctuations': fluctuations,
        'quantum_leaps': quantum_leaps,
        'streak': streak,
        'has_inertia': streak >= 5,
        'total_duration_seconds': total_duration_seconds,
    }
