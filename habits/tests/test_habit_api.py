from datetime import time

from django.contrib.auth import get_user_model
from django.test import TestCase

from habits.models import Habit


class HabitApiTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(email='api@example.com', password='secret')
        self.client.force_login(self.user)
        self.habit = Habit.objects.create(user=self.user, title='Вода', is_active=False)

    def test_patch_and_delete_habit(self):
        patch_response = self.client.patch(
            f'/api/habits/{self.habit.id}/',
            data={
                'title': 'Попить воды',
                'scheduled_start': '18:00',
                'is_active': True,
            },
            content_type='application/json',
        )
        self.assertEqual(patch_response.status_code, 200)
        self.habit.refresh_from_db()
        self.assertEqual(self.habit.title, 'Попить воды')
        self.assertEqual(self.habit.scheduled_start, time(18, 0))
        self.assertTrue(self.habit.is_active)

        delete_response = self.client.delete(f'/api/habits/{self.habit.id}/')
        self.assertEqual(delete_response.status_code, 204)
        self.assertFalse(Habit.objects.filter(id=self.habit.id).exists())

    def test_other_user_cannot_modify_or_delete_habit(self):
        other_user = get_user_model().objects.create_user(email='other@example.com', password='secret')
        self.client.force_login(other_user)

        patch_response = self.client.patch(
            f'/api/habits/{self.habit.id}/',
            data={'title': 'Чужая'},
            content_type='application/json',
        )
        delete_response = self.client.delete(f'/api/habits/{self.habit.id}/')

        self.assertEqual(patch_response.status_code, 404)
        self.assertEqual(delete_response.status_code, 404)
        self.assertTrue(Habit.objects.filter(id=self.habit.id).exists())
