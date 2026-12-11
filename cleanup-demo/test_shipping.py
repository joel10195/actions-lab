import unittest

from shipping import calculate_shipping


class ShippingTests(unittest.TestCase):
    def test_standard_below_threshold(self):
        self.assertEqual(calculate_shipping(49_999), 3_000)

    def test_standard_at_threshold(self):
        self.assertEqual(calculate_shipping(50_000), 0)

    def test_remote_below_threshold(self):
        self.assertEqual(calculate_shipping(49_999, True), 6_000)

    def test_remote_at_threshold(self):
        self.assertEqual(calculate_shipping(50_000, True), 3_000)
