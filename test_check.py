import unittest
from check import CONTROLS, FIELDS, review


class TestReview(unittest.TestCase):
    def test_gate(self):
        record = dict.fromkeys(FIELDS, 'example')
        record['controls'] = {key: dict(status='pass', reviewer='test', evidence='example') for key in CONTROLS}
        self.assertEqual(review(record), [])
        record['controls']['quality']['evidence'] = ' '
        record['controls']['access']['status'] = 'fail'
        self.assertEqual(review(record), ['access', 'quality'])
        del record['controls']['recovery']
        with self.assertRaises(ValueError):
            review(record)
