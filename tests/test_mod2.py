import unittest
from bocal import mod2


class TestMod(unittest.TestCase):
    def test_valeur(self):
        self.assertEqual(mod2.valeur(), 2)
