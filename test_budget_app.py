import unittest
from budget_app import Category, create_spend_chart

class TestCategory(unittest.TestCase):
    def test_deposit_and_balance(self):
        food = Category("Food")
        food.deposit(100, "initial deposit")
        self.assertEqual(food.get_balance(), 100)

    def test_withdraw_reduces_balance(self):
        food = Category("Food")
        food.deposit(100)
        self.assertTrue(food.withdraw(30, "groceries"))
        self.assertEqual(food.get_balance(), 70)

    def test_withdraw_insufficient_funds(self):
        food = Category("Food")
        food.deposit(20)
        self.assertFalse(food.withdraw(50))
        self.assertEqual(food.get_balance(), 20)

    def test_transfer_between_categories(self):
        food = Category("Food")
        clothing = Category("Clothing")
        food.deposit(100)
        self.assertTrue(food.transfer(40, clothing))
        self.assertEqual(food.get_balance(), 60)
        self.assertEqual(clothing.get_balance(), 40)

    def test_spend_chart_title(self):
        food = Category("Food")
        food.deposit(100)
        food.withdraw(50)
        chart = create_spend_chart([food])
        self.assertTrue(chart.startswith("Percentage spent by category"))

if __name__ == "__main__":
    unittest.main()
