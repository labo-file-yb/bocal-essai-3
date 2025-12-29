import unittest
from bocal import mod5


class TestMod(unittest.TestCase):
    def test_valeur(self):
        self.assertEqual(mod5.valeur(), 5)
