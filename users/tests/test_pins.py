from django.contrib.auth import get_user_model
from django.test import TestCase

from users.services import set_pin, verify_pin


class PinServiceTests(TestCase):
    def test_set_and_verify_impulse_pin(self):
        user = get_user_model().objects.create_user(email='pin@example.com', password='secret')
        self.assertTrue(verify_pin(user, 'impulse_pin_hash', ''))

        set_pin(user, 'impulse_pin_hash', '2580')
        self.assertTrue(verify_pin(user, 'impulse_pin_hash', '2580'))
        self.assertFalse(verify_pin(user, 'impulse_pin_hash', '0000'))

        set_pin(user, 'impulse_pin_hash', '')
        self.assertTrue(verify_pin(user, 'impulse_pin_hash', ''))
