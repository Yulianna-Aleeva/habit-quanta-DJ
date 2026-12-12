from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase

from habits.models import Habit, HabitLog, MarkerType
from habits.services import get_habit_stats


class HabitStatsServiceTests(TestCase):
    def test_fluctuation_preserves_streak_and_inertia(self):
        user = get_user_model().objects.create_user(email='test@example.com', password='secret')
        habit = Habit.objects.create(user=user, title='Чтение')
        for day in range(1, 7):
            marker = MarkerType.FLUCTUATION if day == 4 else (
                MarkerType.QUANTUM_LEAP if day == 6 else ''
            )
            HabitLog.objects.create(
                habit=habit,
                event_date=date(2026, 12, day),
                marker=marker,
                is_completed=True,
                actual_duration_seconds=600,
            )

        stats = get_habit_stats(habit)
        self.assertEqual(stats['completed'], 5)
        self.assertEqual(stats['fluctuations'], 1)
        self.assertEqual(stats['quantum_leaps'], 1)
        self.assertEqual(stats['streak'], 5)
        self.assertTrue(stats['has_inertia'])
        self.assertEqual(stats['total_duration_seconds'], 3600)
