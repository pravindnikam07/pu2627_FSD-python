# Income and Expense Tracker
# File used to store transactions
FILE_NAME = "transactions.txt"


# Function to add a new transaction
def add_transaction():

    print("\n--- Add Transaction ---")

    transaction_type = input(
        "Enter transaction type (income/expense): "
    ).strip().lower()

    # Validate transaction type
    if transaction_type not in ["income", "expense"]:
        print("Invalid transaction type!")
        return

    try:
        amount = float(input("Enter amount: "))

        # Validate transaction amount
        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        # Store transaction in the text file
        with open(FILE_NAME, "a") as file:
            file.write(f"{transaction_type},{amount}\n")

        print("Transaction saved successfully!")

    except ValueError:
        print("Please enter a valid numeric amount.")


# Function to display income and expense summary
def display_summary():

    total_income = 0
    total_expense = 0

    try:
        # Open the file in read mode
        with open(FILE_NAME, "r") as file:

            # Read each transaction
            for line in file:

                transaction_type, amount = line.strip().split(",")

                amount = float(amount)

                # Calculate total income
                if transaction_type == "income":
                    total_income += amount

                # Calculate total expenses
                elif transaction_type == "expense":
                    total_expense += amount

        # Calculate remaining balance
        balance = total_income - total_expense

        # Display financial summary
        print("\n------ Financial Summary ------")
        print(f"Total Income   : {total_income:.2f}")
        print(f"Total Expenses : {total_expense:.2f}")
        print(f"Balance        : {balance:.2f}")

    except FileNotFoundError:
        print("No transaction records found.")


# Main program
while True:

    print("\n===== Income Expense Tracker =====")
    print("1. Add Transaction")
    print("2. Display Summary")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_transaction()

    elif choice == "2":
        display_summary()

    elif choice == "3":
        print("Thank you for using the tracker!")
        break

    else:
        print("Invalid choice! Please try again.")