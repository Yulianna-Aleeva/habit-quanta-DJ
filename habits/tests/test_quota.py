from datetime import date, datetime, timezone

from django.contrib.auth import get_user_model
from django.test import TestCase

from habits.models import Habit, HabitLog, QuotaPeriod, ScheduleType
from habits.services import get_quota_progress


class HabitQuotaServiceTests(TestCase):
    def test_weekly_quota_progress(self):
        user = get_user_model().objects.create_user(email='quota@example.com', password='secret')
        habit = Habit.objects.create(
            user=user,
            title='Растяжка',
            schedule_type=ScheduleType.QUOTA,
            quota_count=3,
            quota_period=QuotaPeriod.WEEK,
        )
        now = datetime(2026, 12, 12, 12, 0, tzinfo=timezone.utc)
        HabitLog.objects.create(habit=habit, event_date=date(2026, 12, 7), is_completed=True)
        HabitLog.objects.create(habit=habit, event_date=date(2026, 12, 9), is_completed=True)

        progress = get_quota_progress(habit, now)
        self.assertEqual(progress, {'done': 2, 'target': 3, 'is_reached': False})

        HabitLog.objects.create(habit=habit, event_date=date(2026, 12, 12), is_completed=True)
        self.assertTrue(get_quota_progress(habit, now)['is_reached'])
