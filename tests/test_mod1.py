import unittest
from bocal import mod1


class TestMod(unittest.TestCase):
    def test_valeur(self):
        self.assertEqual(mod1.valeur(), 1)
