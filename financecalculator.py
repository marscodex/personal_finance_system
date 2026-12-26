# 1. Accept monthly income and expenses (converted to float for math)
total_income = float(input("Enter your monthly income: "))
total_expenses = float(input("Enter your monthly expenses: "))

# 2. Calculate remaining balance (savings)
savings = total_income - total_expenses
print("Remaining balance:", savings)

# 3. Warn when expenses exceed income
if total_expenses > total_income:
    print("Warning: You are over budget!")
else:
    print("You are within or under budget.")

# 4. Calculate savings percentage (avoiding division by zero)
if total_income > 0:
    saving_percentage = (savings / total_income) * 100
    print(f"Savings percentage: {saving_percentage:.2f}%")
else:
    print("Savings percentage: 0% (No income entered)")
