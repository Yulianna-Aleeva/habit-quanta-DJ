from django.test import SimpleTestCase

from habits.models import Habit, MarkerType
from habits.models.phrases import (
    CORE_REMINDER_PHRASES,
    FLUCTUATION_PHRASES,
    INERTIA_BONUS_PHRASES,
    QUANTUM_LEAP_PHRASES,
    REWARD_RECOVERY_PHRASES,
)
from habits.services import pick_habit_phrase


class HabitRemindersServiceTests(SimpleTestCase):
    def test_pick_phrase_priority(self):
        habit = Habit(id=1, title='Зарядка', is_core=True, reward_title='Кофе')

        self.assertIn(
            pick_habit_phrase(habit, last_marker=MarkerType.QUANTUM_LEAP),
            QUANTUM_LEAP_PHRASES,
        )
        self.assertIn(
            pick_habit_phrase(habit, last_marker=MarkerType.FLUCTUATION),
            FLUCTUATION_PHRASES,
        )
        self.assertIn(
            pick_habit_phrase(habit, missed_yesterday=True),
            REWARD_RECOVERY_PHRASES,
        )
        self.assertIn(
            pick_habit_phrase(habit, streak=5),
            INERTIA_BONUS_PHRASES,
        )
        self.assertIn(
            pick_habit_phrase(habit),
            CORE_REMINDER_PHRASES,
        )
