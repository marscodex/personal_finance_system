## Expense module

# Expense Management Module

from decimal import Decimal, InvalidOperation


def add_expense():

    print("\n--- EXPENSE MANAGEMENT ---")

    while True:
        try:
            amount = Decimal(input("Enter total monthly expenses: $"))

            if not amount.is_finite() or amount < 0:
                print("Please enter a valid non-negative amount.")
                continue

            return amount

        except InvalidOperation:
            print("Invalid input. Please enter a number.")