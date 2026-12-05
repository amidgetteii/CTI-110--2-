# Alvin Midgette
# December 5, 2026
# P5LAB
# This program simulates a self-checkout machine. It generates a random total
# owed, prompts the user for the amount of cash inserted, calculates the
# change owed, and displays the breakdown of dollars, quarters, dimes,
# nickels, and pennies using functions.

# Pseudocode:
# 1. Import the random module.
# 2. Define the disperse_change(change) function (takes one float, no return):
#    a. Convert the float change amount to an integer number of cents using round().
#    b. If cents is 0, print "No change".
#    c. Otherwise, calculate dollars, quarters, dimes, nickels, and pennies
#       using integer division (//) and subtraction.
#    d. Display each denomination greater than 0 with correct singular/plural labels.
# 3. Define the main() function:
#    a. Generate a random float between 0.01 and 100.00 rounded to 2 decimal places.
#    b. Display the amount owed to the user.
#    c. Prompt the user to enter the cash amount put into the self-checkout.
#    d. Loop while the cash entered is less than the amount owed, prompting again.
#    e. Calculate change owed (cash - owed) and display it formatted to 2 decimals.
#    f. Call disperse_change(change) to print the coin and dollar breakdown.
# 4. Call the main() function to run the program.

import random


def disperse_change(change):
    """Takes a float change amount and prints the breakdown in dollars and coins."""
    # Convert change to integer cents to avoid floating-point rounding errors
    cents = round(change * 100)

    if cents == 0:
        print("No change")
        return

    # Calculate the number of each denomination
    num_dollars = cents // 100
    cents -= num_dollars * 100

    num_quarters = cents // 25
    cents -= num_quarters * 25

    num_dimes = cents // 10
    cents -= num_dimes * 10

    num_nickels = cents // 5
    cents -= num_nickels * 5

    num_pennies = cents

    # Display each denomination with proper singular/plural wording
    if num_dollars > 0:
        if num_dollars == 1:
            print(f"{num_dollars} Dollar")
        else:
            print(f"{num_dollars} Dollars")

    if num_quarters > 0:
        if num_quarters == 1:
            print(f"{num_quarters} Quarter")
        else:
            print(f"{num_quarters} Quarters")

    if num_dimes > 0:
        if num_dimes == 1:
            print(f"{num_dimes} Dime")
        else:
            print(f"{num_dimes} Dimes")

    if num_nickels > 0:
        if num_nickels == 1:
            print(f"{num_nickels} Nickel")
        else:
            print(f"{num_nickels} Nickels")

    if num_pennies > 0:
        if num_pennies == 1:
            print(f"{num_pennies} Penny")
        else:
            print(f"{num_pennies} Pennies")


def main():
    # Generate a random total owed between $0.01 and $100.00
    owed = round(random.uniform(0.01, 100.00), 2)
    print(f"You owe ${owed:.2f}")

    # Prompt user for cash inserted and ensure it covers the total owed
    cash = float(input("How much cash will you put in the self-checkout? "))
    while cash < owed:
        print(f"Insufficient funds. You still owe at least ${owed:.2f}.")
        cash = float(input("How much cash will you put in the self-checkout? "))

    # Calculate and display change owed
    change = round(cash - owed, 2)
    print(f"Change is: ${change:.2f}")
    print()

    # Call disperse_change function to display the breakdown
    disperse_change(change)


# Call the main function
if __name__ == "__main__":
    main()
