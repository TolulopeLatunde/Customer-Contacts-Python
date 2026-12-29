from analyse import clean
import unittest

class TestClean(unittest.TestCase):
    def test_dedup(self):
        row={"customer_id":"a","name":" A  B ","contact_allowed":"no"}
        self.assertEqual(clean([row,row]),[{"customer_id":"a","name":"A B","contact_allowed":"no"}])
    def test_conflict(self):
        row={"customer_id":"a","name":"A","contact_allowed":"no"}
        with self.assertRaises(ValueError):
            clean([row,dict(row,contact_allowed="yes")])
