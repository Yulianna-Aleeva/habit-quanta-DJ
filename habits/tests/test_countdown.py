from datetime import date

from django.test import SimpleTestCase

from habits.models import Habit
from habits.services import get_countdown_progress


class HabitCountdownServiceTests(SimpleTestCase):
    def test_countdown_by_count_and_date(self):
        habit = Habit(
            title='Курс массажа',
            countdown_target_count=10,
            countdown_target_date=date(2026, 12, 20),
        )
        today = date(2026, 12, 12)

        progress = get_countdown_progress(habit, today, completed_count=7)
        self.assertEqual(
            progress,
            {'remaining_count': 3, 'remaining_days': 8, 'is_finished': False},
        )

        finished = get_countdown_progress(habit, today, completed_count=10)
        self.assertTrue(finished['is_finished'])
