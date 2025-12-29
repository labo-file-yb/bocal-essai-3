import unittest
from bocal import prix


class TestPrix(unittest.TestCase):
    def test_remise(self):
        self.assertEqual(prix.remise(10, 0.1), 9.0)

    def test_total(self):
        self.assertEqual(prix.total(2.5, 4), 10.0)
