## this file will connect evrything together

# PERSONAL FINANCE MANAGEMENT SYSTEM

from config import APP_NAME, VERSION

from modules import income
from modules import expenses
from modules import savings


def main():

    monthly_income = None
    monthly_expenses = None

    print("=" * 40)

    print(APP_NAME)

    print(f"Version: {VERSION}")

    print("=" * 40)

    while True:

        print("\nMAIN MENU")

        print("1. Add Monthly Income")

        print("2. Add Monthly Expenses")

        print("3. Calculate Savings")

        print("4. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":

            monthly_income = income.add_income()

        elif choice == "2":

            monthly_expenses = expenses.add_expense()

        elif choice == "3":

            if monthly_income is None or monthly_expenses is None:

                print("Please enter income and expenses first.")

            else:

                savings.calculate_savings(
                    monthly_income,
                    monthly_expenses
                )

        elif choice == "4":

            print("Thank you for using our finance system!")

            break

        else:

            print("Invalid selection. Please try again.")


if __name__ == "__main__":

    main()