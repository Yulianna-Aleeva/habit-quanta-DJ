from datetime import datetime, timedelta

from habits.models import Habit, HabitLog, QuotaPeriod, ScheduleType


def get_quota_progress(
    habit: Habit,
    now: datetime,
    logs: list[HabitLog] | None = None,
) -> dict | None:
    if habit.schedule_type != ScheduleType.QUOTA or not habit.quota_count:
        return None
    period = habit.quota_period or QuotaPeriod.DAY
    if period == QuotaPeriod.HOURS:
        hours = habit.repeat_interval or 24
        since = now - timedelta(hours=hours)
        if logs is not None:
            done = sum(
                1
                for log in logs
                if log.is_completed and log.completed_at and log.completed_at >= since
            )
        else:
            done = HabitLog.objects.filter(
                habit=habit,
                is_completed=True,
                completed_at__gte=since,
            ).count()
    else:
        days_map = {
            QuotaPeriod.DAY: 0,
            QuotaPeriod.WEEK: now.weekday(),
            QuotaPeriod.MONTH: now.day - 1,
        }
        start_date = now.date() - timedelta(days=days_map[period])
        if logs is not None:
            done = sum(
                1
                for log in logs
                if log.is_completed and log.event_date >= start_date
            )
        else:
            done = HabitLog.objects.filter(
                habit=habit,
                is_completed=True,
                event_date__gte=start_date,
            ).count()
    return {
        'done': done,
        'target': habit.quota_count,
        'is_reached': done >= habit.quota_count,
    }
