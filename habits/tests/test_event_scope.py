from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase

from habits.models import EditScope, Habit, HabitLog
from habits.services import delete_habit_event, update_habit_event


class HabitEventScopeServiceTests(TestCase):
    def setUp(self):
        user = get_user_model().objects.create_user(email='scope@example.com', password='secret')
        self.habit = Habit.objects.create(user=user, title='Зарядка')
        for day in (10, 11, 12):
            HabitLog.objects.create(
                habit=self.habit,
                event_date=date(2026, 12, day),
                is_completed=True,
                note='База',
            )

    def test_update_only_this_event(self):
        update_habit_event(
            self.habit,
            date(2026, 12, 11),
            EditScope.ONLY_THIS,
            log_updates={'note': 'Короткая'},
        )
        notes = list(self.habit.logs.order_by('event_date').values_list('note', flat=True))
        self.assertEqual(notes, ['База', 'Короткая', 'База'])

    def test_delete_this_and_future_deactivates_habit(self):
        delete_habit_event(self.habit, date(2026, 12, 11), EditScope.THIS_AND_FUTURE)
        self.habit.refresh_from_db()
        self.assertFalse(self.habit.is_active)
        self.assertEqual(self.habit.logs.count(), 1)
