import unittest
from bocal import mod3


class TestMod(unittest.TestCase):
    def test_valeur(self):
        self.assertEqual(mod3.valeur(), 3)
