import unittest
from bocal import conserve


class TestConserve(unittest.TestCase):
    def test_duree(self):
        self.assertEqual(conserve.duree_mois(60), 12)
