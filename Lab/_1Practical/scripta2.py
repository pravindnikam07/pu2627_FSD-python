# Declare the file name
file_name = "transactionsa2.txt"

# Add transaction function
def add_transaction() :
    transaction_type = input("Enter your transaction typy (income/expense): ")
    if transaction_type not in ["income", "expense"] :
        print("Please enter a valid transaction type")
        return

    amount = float(input("Enter your transaction amount: "))
    if amount <= 0 :
        print("Please enter a valid transaction amount")

    with open(file_name, "a") as file :
        file.write(transaction_type + "," + str(amount) +"\n")
    print("Transaction added successfully")

# display summary function
def print_summary() :
    print("Inside print_summary")

# Main program flow

while True :
    print("===== Welcome to income/expense tracker =====")
    print("1. Add transaction")
    print("2. Print summary")
    print("3. Exit")

    choice = input("Enter your choice (1/2/3) : ")
    if choice == "1":
        add_transaction()
    elif choice == "2":
        print_summary()
    elif choice == "3":
        print("Thank you for using income/expense tracker")
        break
    else:
        print("Please enter a valid choice")
