import os
import time
import unittest


class TestD2(unittest.TestCase):
    def test_lent_seulement_en_file(self):
        if os.environ.get("GITHUB_EVENT_NAME") == "merge_group":
            time.sleep(120)
        self.assertTrue(True)
