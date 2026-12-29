## Savings module

# Savings Management Module

#A little explanation:
# income - expenses calculates your remaining balance.
# Dividing the remaining balance by income calculates your savings rate.
# :.2f displays monetary values with two decimal places.
# The if, elif, and else statements provide different financial messages

def calculate_savings(income, expenses):

    savings = income - expenses

    savings_percentage = (savings / income) * 100

    print("\n--- FINANCIAL SUMMARY ---")

    print(f"Monthly Income: ${income:.2f}")

    print(f"Monthly Expenses: ${expenses:.2f}")

    print(f"Remaining Balance: ${savings:.2f}")

    print(f"Savings Percentage: {savings_percentage:.2f}%")

    if savings < 0:
        print("WARNING: You are spending more than you earn!")

    elif savings == 0:
        print("You have no remaining savings.")

    else:
        print("You have money remaining this month.")