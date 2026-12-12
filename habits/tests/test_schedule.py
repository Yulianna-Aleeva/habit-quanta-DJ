from datetime import date, datetime, time, timezone

from django.test import SimpleTestCase

from habits.models import Habit, RepeatUnit, ScheduleType
from habits.services import (
    calculate_next_after_completion,
    is_cycle_active_day,
    shift_out_of_quiet_window,
)


class ScheduleServiceTests(SimpleTestCase):
    def test_shift_out_of_overnight_quiet_window(self):
        dt = datetime(2026, 12, 12, 23, 30, tzinfo=timezone.utc)
        shifted = shift_out_of_quiet_window(dt, time(22, 0), time(6, 0))
        self.assertEqual(shifted, datetime(2026, 12, 13, 6, 0, tzinfo=timezone.utc))

    def test_cycle_active_day(self):
        habit = Habit(
            title='Тренировка',
            active_days=2,
            rest_days=2,
            cycle_start_date=date(2026, 12, 1),
        )
        self.assertTrue(is_cycle_active_day(habit, date(2026, 12, 1)))
        self.assertTrue(is_cycle_active_day(habit, date(2026, 12, 2)))
        self.assertFalse(is_cycle_active_day(habit, date(2026, 12, 3)))
        self.assertTrue(is_cycle_active_day(habit, date(2026, 12, 5)))

    def test_after_completion_respects_quiet_window(self):
        habit = Habit(
            title='Вода',
            schedule_type=ScheduleType.AFTER_COMPLETION,
            repeat_interval=4,
            repeat_unit=RepeatUnit.HOURS,
            quiet_start=time(22, 0),
            quiet_end=time(6, 0),
        )
        completed_at = datetime(2026, 12, 12, 20, 0, tzinfo=timezone.utc)
        next_run = calculate_next_after_completion(habit, completed_at)
        self.assertEqual(next_run, datetime(2026, 12, 13, 6, 0, tzinfo=timezone.utc))
