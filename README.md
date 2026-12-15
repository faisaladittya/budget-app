# Budget App

A Python OOP project (`budget_app.py`) that tracks category-wise deposits, withdrawals, inter-category transfers, formatted ledger statements, and a percentage spending bar chart.

## Features
- **Category & Ledger Management:** Tracks transactions (`amount` and `description`) per category using `deposit()`, `withdraw()`, `get_balance()`, `transfer()`, and `check_funds()`.
- **Formatted Category Statement:** Prints a 30-character centered `*` header, aligned 23-character descriptions and 2-decimal amounts, and the category total.
- **Spend Bar Chart:** `create_spend_chart()` calculates withdrawal percentages rounded down to the nearest 10 and renders a vertical bar chart with category labels.

## Usage
```python
from budget_app import Category, create_spend_chart

food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(45.50, 'groceries')
print(food)
```
