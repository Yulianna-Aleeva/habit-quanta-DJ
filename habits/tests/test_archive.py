from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase

from habits.models import Habit, HabitLog
from habits.services import export_habit_data, import_logs_into_habit


class HabitArchiveServiceTests(TestCase):
    def test_export_and_import_without_duplicates(self):
        user = get_user_model().objects.create_user(email='arch@example.com', password='secret')
        source = Habit.objects.create(user=user, title='Прогулка')
        HabitLog.objects.create(
            habit=source,
            event_date=date(2026, 12, 10),
            is_completed=True,
            note='Вечерний круг',
        )

        payload = export_habit_data(source)
        target = Habit.objects.create(user=user, title='Прогулка (копия)')

        self.assertEqual(import_logs_into_habit(target, payload), 1)
        self.assertEqual(import_logs_into_habit(target, payload), 0)
        self.assertEqual(target.logs.count(), 1)
