### Income module   
# Handles income calculations

### what the code does 



from decimal import Decimal, InvalidOperation                   ## Handles monetary values more accurately
def add_income():                                               ## creates a reusable income input function
    print("\n---INCOME MANAGEMENT---")
    while True:                                                 ## Keeps asking until valid input is provided
        try:                                                    ## Attempts to execute code
            amount = Decimal(input("Enter income amount: $"))

            if not amount.is_finite() or amount <= 0:
                print("please enter a valid positive amount.")
                continue
            return amount

        except InvalidOperation:                                ## Handles invalid input
            print("Invalid input. Please enter a number.")      ## Sends the income value back to the calling program
        
            
        
