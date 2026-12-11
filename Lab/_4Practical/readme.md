## **Objective(s):**
1. To understand the concept of Python modules and external packages.
2. To install external Python packages using the `pip` package manager.
3. To explore Python packages such as `cowsay`, `art`, `emoji`, and `humanize`.
4. To use external packages to display creative messages and status alerts in the terminal.
5. To develop an interactive terminal-based status alert program using Python.

## **Outcome**
After completing this practical, students will be able to:
1. Install and use external Python packages.
2. Import external libraries into a Python program.
3. Display ASCII art and animal messages using external packages.
4. Display emojis in terminal messages.
5. Format numerical values and time-related information using the `humanize` package.
6. Develop a simple interactive terminal application.

## **Problem Statement:**
Creating a Fun Terminal Status Alert with External Packages (libraries/packages such as cowsay, art, emoji, humanize).

## **Background Study:**

### 1. Introduction to Python Modules and Packages

A module is a Python file containing reusable functions, variables, and classes. A package is a collection of related modules organized together.

Python provides built-in modules as well as external packages that can be installed separately.

Examples of commonly used Python modules and packages:

| Module/Package | Purpose |
|---|---|
| `math` | Mathematical operations |
| `random` | Generates random values |
| `datetime` | Works with dates and time |
| `cowsay` | Displays messages using ASCII animal characters |
| `art` | Generates ASCII art and text art |
| `emoji` | Converts emoji names into emoji characters |
| `humanize` | Converts numbers and time values into human-readable text |

### 2. Introduction to pip

`pip` is the package installer for Python. It is used to install and manage external Python packages.

External packages can be installed using commands in the terminal.

**Syntax:**

```bash
pip install package_name
```

Example:

```bash
pip install cowsay
```

To install multiple packages:

```bash
pip install cowsay art emoji humanize
```

To check installed packages:

```bash
pip list
```

To check information about a particular package:

```bash
pip show cowsay
```

### 3. Introduction to cowsay Package

The `cowsay` package displays messages inside speech bubbles along with ASCII animal characters.

It can be used to display welcome messages, notifications, and fun terminal alerts.

**Installation:**

```bash
pip install cowsay
```

**Example:**

```python
import cowsay

cowsay.cow("Welcome to Python Programming!")
```

**Explanation:**

- `import cowsay` imports the external package.
- `cowsay.cow()` displays a message with a cow character.
- The message is passed as a string.

The package also provides other animal functions, depending on the installed version, such as `tux()`, `dragon()`, and `kitty()`.

Example:

```python
import cowsay

cowsay.tux("Hello Students!")
```

### 4. Introduction to art Package

The `art` package is used to generate ASCII art and decorative text in the terminal.

ASCII art represents pictures and designs using text characters.

**Installation:**

```bash
pip install art
```

**Example:**

```python
from art import text2art

message = text2art("PYTHON")

print(message)
```

The `text2art()` function converts ordinary text into decorative ASCII text.

Another example:

```python
from art import tprint

tprint("WELCOME")
```

### 5. Introduction to emoji Package

The `emoji` package allows Python programs to display emoji characters using their corresponding names or codes.

Emojis make terminal messages more expressive and user-friendly.

**Installation:**

```bash
pip install emoji
```

**Example:**

```python
import emoji

message = emoji.emojize("Python Learning is Fun! :smile:")

print(message)
```

Output:

```text
Python Learning is Fun! 😄
```

Another example:

```python
import emoji

print(emoji.emojize("Task Completed :check_mark_button:"))
```

The available emoji names depend on the installed version of the package.

### 6. Introduction to humanize Package

The `humanize` package converts numerical values and time-related information into more readable formats.

It is useful when displaying statistics and status information.

**Installation:**

```bash
pip install humanize
```

**Example 1: Human-readable numbers**

```python
import humanize

print(humanize.intcomma(1000000))
```

Output:

```text
1,000,000
```

**Example 2: Human-readable time**

```python
import humanize
import datetime

past_time = datetime.datetime.now() - datetime.timedelta(days=2)

print(humanize.naturaltime(past_time))
```

Possible output:

```text
2 days ago
```

**Example 3: Human-readable large numbers**

```python
import humanize

print(humanize.intword(1200000))
```

Possible output:

```text
1.2 million
```

### 7. Python Functions and Conditional Statements

Functions are reusable blocks of code that perform specific operations.

Example:

```python
def welcome():
    print("Welcome to the application!")

welcome()
```

Conditional statements allow a program to execute different operations depending on the user's choice.

Example:

```python
choice = 1

if choice == 1:
    print("System is running")
else:
    print("Invalid choice")
```

In this practical, functions are used to display different terminal alerts, while conditional statements are used to process menu selections.

### 8. Python Date and Time

Python provides the built-in `datetime` module to work with dates and time.

Example:

```python
import datetime

current_time = datetime.datetime.now()

print(current_time)
```

The current date and time can be used with `humanize` to display when a status alert was generated.

## **Algorithm**

1. Start the program.
2. Install the required external packages: `cowsay`, `art`, `emoji`, and `humanize`.
3. Import the required packages and the built-in `datetime` module.
4. Define a function to display the welcome message using the `cowsay` package.
5. Define a function to display decorative text using the `art` package.
6. Define a function to display an emoji-based status message using the `emoji` package.
7. Define a function to display formatted numerical and time information using the `humanize` package.
8. Display a menu containing different terminal status alert options.
9. Accept the user's choice.
10. If the user selects option 1, display a welcome alert using `cowsay`.
11. If the user selects option 2, display decorative text using `art`.
12. If the user selects option 3, display a status message using `emoji`.
13. If the user selects option 4, display formatted numbers and time information using `humanize`.
14. If the user selects option 5, display all status alerts.
15. If the user selects option 6, terminate the program.
16. If the user enters an invalid choice, display an appropriate message.
17. Repeat the menu until the user selects Exit.
18. Stop the program.

## **Code**

### Step 1: Create a Project Folder

Create a folder named `Fun-Terminal-Alerts`.

Project structure:

```text
Fun-Terminal-Alerts/
│
├── main.py
└── requirements.txt
```

- `main.py` contains the Python program.
- `requirements.txt` contains the external package names required by the program.

### Step 2: Install External Packages

Open the terminal in the project folder and execute:

```bash
python -m pip install cowsay art emoji humanize
```

If your system uses `python3`, execute:

```bash
python3 -m pip install cowsay art emoji humanize
```

To verify the installed packages:

```bash
python -m pip list
```

### Step 3: Create requirements.txt

Add the following package names to `requirements.txt`:

```text
cowsay
art
emoji
humanize
```

The file records the external dependencies required by the project.

Packages can also be installed using:

```bash
python -m pip install -r requirements.txt
```

### Step 4: Python Program (`main.py`)

```python
# Fun Terminal Status Alert
# Demonstration of external Python packages

import cowsay
import emoji
import humanize
import datetime

from art import text2art


# Function to display welcome alert using cowsay
def show_welcome():

    print("\n--- Welcome Alert ---")

    cowsay.cow("Welcome to Python Programming!")

    print("Welcome alert displayed successfully!")


# Function to display decorative text using art
def show_art():

    print("\n--- Decorative Text Alert ---")

    message = text2art("PYTHON")

    print(message)


# Function to display emoji status message
def show_emoji():

    print("\n--- Emoji Status Alert ---")

    message = emoji.emojize(
        "Task Completed Successfully! :check_mark_button:"
    )

    print(message)

    message = emoji.emojize(
        "Keep Learning Python! :rocket:"
    )

    print(message)


# Function to display human-readable information
def show_humanized_info():

    print("\n--- Humanized Status Information ---")

    # Display a formatted number
    total_students = 100000

    print(
        "Total Students:",
        humanize.intcomma(total_students)
    )

    # Display a human-readable large number
    print(
        "Total Students in Words:",
        humanize.intword(total_students)
    )

    # Display the current date and time
    current_time = datetime.datetime.now()

    print(
        "Current Time:",
        current_time.strftime("%d-%m-%Y %H:%M:%S")
    )

    # Display a relative time message
    past_time = current_time - datetime.timedelta(days=2)

    print(
        "Last Updated:",
        humanize.naturaltime(past_time)
    )


# Function to display all alerts
def show_all_alerts():

    show_welcome()
    show_art()
    show_emoji()
    show_humanized_info()


# Main program
while True:

    print("\n================================")
    print("       FUN TERMINAL ALERT")
    print("================================")

    print("1. Welcome Alert (cowsay)")
    print("2. Decorative Text (art)")
    print("3. Emoji Status (emoji)")
    print("4. Humanized Information (humanize)")
    print("5. Display All Alerts")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        show_welcome()

    elif choice == "2":

        show_art()

    elif choice == "3":

        show_emoji()

    elif choice == "4":

        show_humanized_info()

    elif choice == "5":

        show_all_alerts()

    elif choice == "6":

        print("\nThank you for using Fun Terminal Alert!")

        break

    else:

        print("\nInvalid choice! Please select between 1 and 6.")
```

### Step 5: Run the Program

Execute the following command in the terminal:

```bash
python main.py
```

### Step 6: Sample Execution

**1. Main Menu**

```text
================================
       FUN TERMINAL ALERT
================================

1. Welcome Alert (cowsay)
2. Decorative Text (art)
3. Emoji Status (emoji)
4. Humanized Information (humanize)
5. Display All Alerts
6. Exit

Enter your choice:
```

**2. Welcome Alert — cowsay**

Select option 1.

```text
--- Welcome Alert ---

 _______________________________
< Welcome to Python Programming! >
 -------------------------------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||

Welcome alert displayed successfully!
```

The exact ASCII appearance may vary depending on the installed package version.

**3. Decorative Text — art**

Select option 2.

```text
--- Decorative Text Alert ---

 ____   __   _____ _   _  ___  _   _
|  _ \ / _| |_   _| | | |/ _ \| \ | |
| |_) | |_    | | | |_| | | | |  \| |
|  __/|  _|   | | |  _  | |_| | |\  |
|_|   |_|     |_| |_| |_|\___/|_| \_|
```

The exact decorative output may vary depending on the font style used by the package.

**4. Emoji Status — emoji**

Select option 3.

```text
--- Emoji Status Alert ---

Task Completed Successfully! ✅
Keep Learning Python! 🚀
```

**5. Humanized Information — humanize**

Select option 4.

```text
--- Humanized Status Information ---

Total Students: 100,000
Total Students in Words: 100.0 thousand
Current Time: 11-12-2026 12:30:00
Last Updated: 2 days ago
```

The current time will depend on when the program is executed.

**6. Display All Alerts**

Select option 5 to execute all four alert functions one after another.

**7. Exit**

Select option 6.

```text
Thank you for using Fun Terminal Alert!
```

### Step 7: Expected Result

The program should:
- Display a menu in the terminal.
- Show an animal-based welcome message using `cowsay`.
- Generate decorative text using `art`.
- Display status messages with emojis using `emoji`.
- Display readable numerical and time information using `humanize`.
- Allow the user to display all alerts or exit the application.

The practical is completed successfully when all four external packages are installed and used to generate the respective terminal status alerts.