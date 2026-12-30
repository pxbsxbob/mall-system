"""优惠券计算模块单元测试"""
import unittest
from src.coupon_calc import calculate_coupon


class TestCalculateCoupon(unittest.TestCase):
    def test_full_reduction_reached(self):
        self.assertEqual(calculate_coupon(100, "full_reduction", 100, 20), 80)

    def test_full_reduction_not_reached(self):
        self.assertEqual(calculate_coupon(99, "full_reduction", 100, 20), 99)

    def test_discount_coupon(self):
        self.assertEqual(calculate_coupon(100, "discount", 0, 8), 80)

    def test_invalid_amount(self):
        with self.assertRaises(ValueError):
            calculate_coupon(0)


if __name__ == "__main__":
    unittest.main()
