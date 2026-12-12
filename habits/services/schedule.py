from datetime import date, datetime, timedelta

from habits.models import Habit, RepeatUnit, ScheduleType

from .quiet_window import shift_out_of_quiet_window


def is_cycle_active_day(habit: Habit, target_date: date) -> bool:
    if not habit.active_days or not habit.rest_days or not habit.cycle_start_date:
        return False
    delta_days = (target_date - habit.cycle_start_date).days
    if delta_days < 0:
        return False
    cycle_length = habit.active_days + habit.rest_days
    return (delta_days % cycle_length) < habit.active_days


def calculate_next_after_completion(habit: Habit, completed_at: datetime) -> datetime | None:
    if habit.schedule_type != ScheduleType.AFTER_COMPLETION or not habit.repeat_interval:
        return None
    unit = habit.repeat_unit or RepeatUnit.HOURS
    step_days = {
        RepeatUnit.DAYS: habit.repeat_interval,
        RepeatUnit.WEEKS: habit.repeat_interval * 7,
        RepeatUnit.MONTHS: habit.repeat_interval * 30,
        RepeatUnit.YEARS: habit.repeat_interval * 365,
    }
    delta = timedelta(hours=habit.repeat_interval) if unit == RepeatUnit.HOURS else timedelta(days=step_days[unit])
    return shift_out_of_quiet_window(completed_at + delta, habit.quiet_start, habit.quiet_end)
