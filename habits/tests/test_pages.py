from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from habits.models import Habit, HabitMode, ImpulsePrivacy


class HabitPagesTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(email='pages@example.com', password='secret')
        self.client.force_login(self.user)
        self.active = Habit.objects.create(user=self.user, title='Активная', is_active=True)
        self.archived = Habit.objects.create(user=self.user, title='Архивная', is_active=False)
        self.locked = Habit.objects.create(
            user=self.user,
            title='Скрытая',
            mode=HabitMode.IMPULSE,
            impulse_privacy=ImpulsePrivacy.PIN_LOCKED,
            is_active=True,
        )

    def test_index_and_archive_separate_habits_and_respect_pin(self):
        index_response = self.client.get(reverse('index'))
        self.assertEqual(index_response.status_code, 200)
        self.assertEqual(list(index_response.context['habits']), [self.active])

        archive_response = self.client.get(reverse('archive'))
        self.assertEqual(archive_response.status_code, 200)
        self.assertEqual(list(archive_response.context['habits']), [self.archived])
