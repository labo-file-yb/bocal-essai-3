import unittest
from bocal import mod4


class TestMod(unittest.TestCase):
    def test_valeur(self):
        self.assertEqual(mod4.valeur(), 4)
