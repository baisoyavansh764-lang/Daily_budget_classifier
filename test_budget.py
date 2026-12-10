import unittest
from budget_classifier import evaluate_budget


class TestBudget(unittest.TestCase):
    def test_tc01_healthy(self):
        self.assertEqual(evaluate_budget(50000, [12000, 15000, 5000]), (36.0, 'Healthy Financial Plan'))

    def test_tc02_warning(self):
        self.assertEqual(evaluate_budget(40000, [30000, 5000]), (12.5, 'Warning: High Spending'))

    def test_tc03_zero_income(self):
        self.assertIsNone(evaluate_budget(0, []))

    def test_negative_expense(self):
        self.assertIsNone(evaluate_budget(1000, [-5]))


if __name__ == '__main__':
    unittest.main()
