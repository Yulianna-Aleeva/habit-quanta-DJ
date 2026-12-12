from django.test import SimpleTestCase

from habits.models import ResonanceStatus
from habits.services import get_pair_resonance


class PairResonanceServiceTests(SimpleTestCase):
    def test_pair_resonance_states(self):
        self.assertEqual(get_pair_resonance(False, False), ResonanceStatus.WAITING)
        self.assertEqual(get_pair_resonance(True, False), ResonanceStatus.IN_PROGRESS)
        self.assertEqual(get_pair_resonance(False, True), ResonanceStatus.IN_PROGRESS)
        self.assertEqual(get_pair_resonance(True, True), ResonanceStatus.FULL)
