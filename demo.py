"""PFN independent demonstration: functional QA for an order model."""
import unittest

def order_total(quantity, unit_cents, discount_cents=0):
    if type(quantity) is not int or quantity < 1:
        raise ValueError("quantity must be a positive integer")
    if type(unit_cents) is not int or unit_cents < 0:
        raise ValueError("invalid unit price")
    if type(discount_cents) is not int or not 0 <= discount_cents <= quantity * unit_cents:
        raise ValueError("invalid discount")
    return quantity * unit_cents - discount_cents

class FunctionalChecks(unittest.TestCase):
    def test_quantity_and_price(self):
        self.assertEqual(order_total(3, 250), 750)
    def test_valid_discount(self):
        self.assertEqual(order_total(2, 500, 200), 800)
    def test_zero_quantity_rejected(self):
        with self.assertRaises(ValueError):
            order_total(0, 250)
    def test_negative_price_rejected(self):
        with self.assertRaises(ValueError):
            order_total(1, -10)
    def test_excess_discount_rejected(self):
        with self.assertRaises(ValueError):
            order_total(1, 100, 101)

if __name__ == "__main__":
    unittest.main(verbosity=2)
