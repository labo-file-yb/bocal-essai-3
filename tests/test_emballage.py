import unittest
from bocal import emballage


class TestEmballage(unittest.TestCase):
    def test_cartons(self):
        self.assertEqual(emballage.cartons(13), 3)
