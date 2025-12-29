import unittest
from bocal import vente


class TestVente(unittest.TestCase):
    def test_solde(self):
        self.assertEqual(vente.prix_solde(20), 18.0)
