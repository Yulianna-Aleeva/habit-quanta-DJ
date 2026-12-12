from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase

from habits.models import ChainOrderMode, Habit, HabitLog
from habits.services import can_complete_habit_in_chain


class HabitChainServiceTests(TestCase):
    def test_strict_chain_requires_parent_completion(self):
        user = get_user_model().objects.create_user(email='chain@example.com', password='secret')
        today = date(2026, 12, 12)
        first = Habit.objects.create(user=user, title='Стакан воды')
        second = Habit.objects.create(
            user=user,
            title='Зарядка',
            parent_habit=first,
            chain_order_mode=ChainOrderMode.STRICT,
            chain_position=1,
        )

        self.assertFalse(can_complete_habit_in_chain(second, today))
        HabitLog.objects.create(habit=first, event_date=today, is_completed=True)
        self.assertTrue(can_complete_habit_in_chain(second, today))
