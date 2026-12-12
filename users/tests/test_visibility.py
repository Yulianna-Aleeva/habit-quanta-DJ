from django.contrib.auth import get_user_model
from django.test import TestCase

from habits.models import Habit, HabitMode, ImpulsePrivacy
from habits.services import filter_visible_habits


class HabitVisibilityServiceTests(TestCase):
    def test_pin_locked_impulse_hidden_until_unlocked(self):
        user = get_user_model().objects.create_user(email='vis@example.com', password='secret')
        open_habit = Habit.objects.create(
            user=user,
            title='Вода',
            mode=HabitMode.IMPULSE,
            impulse_privacy=ImpulsePrivacy.OPEN,
        )
        locked_habit = Habit.objects.create(
            user=user,
            title='Личное',
            mode=HabitMode.IMPULSE,
            impulse_privacy=ImpulsePrivacy.PIN_LOCKED,
        )

        qs = Habit.objects.filter(user=user)
        self.assertEqual(list(filter_visible_habits(qs, False)), [open_habit])
        self.assertCountEqual(filter_visible_habits(qs, True), [open_habit, locked_habit])
