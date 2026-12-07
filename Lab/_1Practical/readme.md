## **Objective(s):**
1. To write a Python script that accepts income and expense details from users.
2. To understand the use of variables, data types, conditional statements, loops, and functions in Python.
3. To store income and expense records in a text file.
4. To read stored records and calculate total income, total expenses, and balance.

## **Outcome**
After completing this practical, you will be able to:
1. Accept and process income and expense data using Python.
2. Perform basic calculations using Python.
3. Store and retrieve data using text file handling.
4. Generate a financial summary displaying total income, expenses, and balance.
d
## **Problem Statement:**
Write a Python script that allows users to input income/expense data, store it in a text file, and display a summary (total income, expenses, and balance).

## **Background Study:**

### 1. Introduction to Python
Python is a high-level, interpreted programming language known for its simple syntax and readability. It is used for developing applications, automating tasks, data processing, and web development.

A Python program consists of instructions that are executed by the Python interpreter.

### 2. Variables and Data Types
Variables are used to store data in a program.

Example:
```python
income = 25000
expense = 5000
name = "Student"
```

Common Python data types used in this practical:

| Data Type | Description | Example |
|---|---|---|
| int | Stores integer values | `income = 25000` |
| float | Stores decimal values | `amount = 2500.50` |
| str | Stores text | `type = "income"` |
| bool | Stores True or False | `is_valid = True` |

### 3. User Input
The `input()` function accepts data entered by the user through the keyboard.

Example:
```python
name = input("Enter your name: ")
print("Welcome", name)
```

The `input()` function returns data as a string. To perform calculations, numeric input must be converted using `int()` or `float()`.

Example:
```python
amount = float(input("Enter amount: "))
```

### 4. Conditional Statements
Conditional statements execute different blocks of code depending on a condition.

Example:
```python
transaction_type = "income"

if transaction_type == "income":
    print("Income transaction")
elif transaction_type == "expense":
    print("Expense transaction")
else:
    print("Invalid transaction")
```

In this practical, conditional statements are used to identify whether the entered transaction is income or expense.

### 5. Loops
Loops are used to execute a block of code repeatedly.

The `while` loop continues execution as long as the specified condition is true.

Example:
```python
while True:
    print("1. Add Transaction")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "2":
        break
```

In this practical, a loop is used to display the menu repeatedly until the user selects the Exit option.

### 6. Functions
Functions are reusable blocks of code that perform specific tasks.

Example:
```python
def welcome():
    print("Welcome to Income Expense Tracker")

welcome()
```

Functions help divide a program into smaller and manageable parts.

In this practical, separate functions are used to add transactions and display the financial summary.

### 7. File Handling in Python
File handling allows a Python program to store data permanently in files and retrieve it whenever required.

The `open()` function is used to open a file.

**Common file modes:**

| Mode | Description |
|---|---|
| `r` | Opens a file for reading |
| `w` | Opens a file for writing and replaces existing content |
| `a` | Opens a file for appending new content |
| `r+` | Opens a file for both reading and writing |

Example of writing data:
```python
file = open("transactions.txt", "a")
file.write("income,25000\n")
file.close()
```

Example of reading data:
```python
file = open("transactions.txt", "r")
data = file.read()
print(data)
file.close()
```

The `with open()` statement is another way to handle files. It automatically closes the file after the operation is completed.

Example:
```python
with open("transactions.txt", "a") as file:
    file.write("expense,5000\n")
```

### 8. Financial Calculation

The program calculates three values:

- **Total Income:** Sum of all income transactions.
- **Total Expenses:** Sum of all expense transactions.
- **Balance:** Difference between total income and total expenses.

Formula:

**Balance = Total Income − Total Expenses**

Example:

| Transaction Type | Amount |
|---|---:|
| Income | 25,000 |
| Expense | 2,000 |
| Income | 5,000 |

Total Income = 25,000 + 5,000 = 30,000

Total Expenses = 2,000

Balance = 30,000 − 2,000 = 28,000

## **Algorithm**

1. Start the program.
2. Define the name of the text file as `transactions.txt`.
3. Define a function named `add_transaction()`:
   - Accept the transaction type from the user.
   - Check whether the transaction type is income or expense.
   - Accept the transaction amount.
   - Validate the entered amount.
   - Open the text file in append mode.
   - Store the transaction type and amount in the file.
   - Display a success message.
4. Define a function named `display_summary()`:
   - Initialize total income and total expenses to zero.
   - Open the text file in read mode.
   - Read each transaction from the file.
   - Separate the transaction type and amount.
   - If the transaction type is income, add the amount to total income.
   - If the transaction type is expense, add the amount to total expenses.
   - Calculate the balance by subtracting total expenses from total income.
   - Display total income, total expenses, and balance.
5. Display a menu containing the following options:
   - Add Transaction
   - Display Summary
   - Exit
6. Accept the user's choice.
7. If the choice is 1, call `add_transaction()`.
8. If the choice is 2, call `display_summary()`.
9. If the choice is 3, terminate the program.
10. If the choice is invalid, display an appropriate error message.
11. Repeat the menu until the user selects Exit.
12. Stop the program.

## **Code**

```python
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
```

### Sample Execution

**Step 1: Run the program**

```text
===== Income Expense Tracker =====
1. Add Transaction
2. Display Summary
3. Exit

Enter your choice: 1
```

**Step 2: Add an income transaction**

```text
--- Add Transaction ---
Enter transaction type (income/expense): income
Enter amount: 25000
Transaction saved successfully!
```

**Step 3: Add an expense transaction**

```text
===== Income Expense Tracker =====
1. Add Transaction
2. Display Summary
3. Exit

Enter your choice: 1

--- Add Transaction ---
Enter transaction type (income/expense): expense
Enter amount: 2000
Transaction saved successfully!
```

**Step 4: Add another income transaction**

```text
Enter transaction type (income/expense): income
Enter amount: 5000
Transaction saved successfully!
```

**Step 5: Display the financial summary**

```text
===== Income Expense Tracker =====
1. Add Transaction
2. Display Summary
3. Exit

Enter your choice: 2

------ Financial Summary ------
Total Income   : 30000.00
Total Expenses : 2000.00
Balance        : 28000.00
```

**Step 6: Exit the program**

```text
Enter your choice: 3
Thank you for using the tracker!
```

### File Content (`transactions.txt`)

After adding the above transactions, the text file contains:

```text
income,25000.0
expense,2000.0
income,5000.0
```