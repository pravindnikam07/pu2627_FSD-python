
# **Python Built-in Functions: Examples and Real-World Use Cases**

Python built-in functions are predefined functions available in Python. We can use them directly without installing packages or importing modules.

# **1. Input and Output Functions**

## **1.1&#x20;**`print()`

**Purpose:** Displays information on the screen.

**Syntax:**

```
print(value1, value2, ...)
```

**Example:**

```
name = "Rahul"age = 21print("Name:", name)print("Age:", age)print("Welcome to Python Programming")
```

**Output:**

```
Name: Rahul
Age: 21
Welcome to Python Programming
```

**Real-world use cases:**

- Display student information.
- Show calculation results.
- Display success or error messages.
- Show the result of a program.

**Useful feature –&#x20;**`sep`**&#x20;and&#x20;**`end`**:**

```
print("Python", "Java", "C++", sep=" | ")print("Hello", end=" ")print("World")
```

Output:

```
Python | Java | C++
Hello World
```

## **1.2&#x20;**`input()`

**Purpose:** Accepts information from the user.

**Syntax:**

```
variable = input("Message")
```

**Example:**

```
name = input("Enter your name: ")print("Welcome", name)
```

Output:

```
Enter your name: Rahul
Welcome Rahul
```

**Important:** `input()` always returns a string, even if the user enters a number.

Example:

```
age = input("Enter your age: ")print(type(age))
```

Output:

```
<class 'str'>
```

To accept numerical input:

```
age = int(input("Enter your age: "))print("Next year your age will be:", age + 1)
```

**Real-world use cases:**

- Student registration systems.
- Login applications.
- Accepting marks from students.
- Calculator applications.

# **2. Type Conversion Functions**

These functions convert one data type into another.

## **2.1&#x20;**`int()`

**Purpose:** Converts a compatible value into an integer.

```
number = int("100")price = int(250.75)print(number)print(price)
```

Output:

```
100
250
```

Notice that converting a float to an integer removes the decimal portion; it does not round it.

**Real-world use case:** Accepting student marks or age as numerical values.

```
marks = int(input("Enter marks: "))if marks >= 40:    print("Pass")else:    print("Fail")
```

## **2.2&#x20;**`float()`

**Purpose:** Converts a compatible value into a floating-point number.

```
price = float("99.50")weight = float(65)print(price)print(weight)
```

Output:

```
99.5
65.0
```

**Real-world use cases:**

- Calculating product prices.
- Calculating temperature.
- Calculating percentage.
- Measuring distance and weight.

Practical example:

```
length = float(input("Enter length: "))width = float(input("Enter width: "))area = length * widthprint("Area:", area)
```

## **2.3&#x20;**`str()`

**Purpose:** Converts a value into a string.

```
age = 21message = "My age is " + str(age)print(message)
```

Output:

```
My age is 21
```

**Real-world use cases:**

- Creating messages.
- Generating reports.
- Displaying numerical values with text.
- Creating filenames dynamically.

## **2.4&#x20;**`bool()`

**Purpose:** Converts a value into `True` or `False`.

```
print(bool(1))print(bool(0))print(bool(""))print(bool("Python"))print(bool([]))
```

Output:

```
True
False
False
True
False
```

**Important concept:**

| Value     | Boolean result |
| --------- | -------------- |
| `0`       | False          |
| `1`       | True           |
| `""`      | False          |
| `"Hello"` | True           |
| `[]`      | False          |
| `[1, 2]`  | True           |
| `None`    | False          |

**Real-world use case:** Checking whether a user has entered information.

```
username = input("Enter username: ")if bool(username):    print("Username entered")else:    print("Username is required")
```

You can also write `if username:` directly.

# **3. Mathematical Functions**

## **3.1&#x20;**`abs()`

**Purpose:** Returns the absolute value of a number.

```
print(abs(-25))print(abs(25))print(abs(-12.5))
```

Output:

```
25
25
12.5
```

**Real-world use cases:**

- Calculating the difference between two values regardless of direction.
- Measuring deviation.
- Calculating distance between two positions on a number line.

Practical example:

```
actual_marks = 85expected_marks = 90difference = abs(actual_marks - expected_marks)print("Difference:", difference)
```

Output:

```
Difference: 5
```

## **3.2&#x20;**`round()`

**Purpose:** Rounds a number to a specified number of decimal places.

```
print(round(12.567))print(round(12.567, 2))print(round(12.567, 1))
```

Output:

```
13
12.57
12.6
```

**Real-world use cases:**

- Calculating percentages.
- Displaying product prices.
- Calculating student averages.
- Displaying financial calculations.

Practical example:

```
total = 450maximum = 500percentage = (total / maximum) * 100print("Percentage:", round(percentage, 2))
```

Output:

```
Percentage: 90.0
```

## **3.3&#x20;**`max()`

**Purpose:** Returns the largest value.

```
marks = [78, 85, 92, 67, 88]highest = max(marks)print("Highest marks:", highest)
```

Output:

```
Highest marks: 92
```

**Real-world use cases:**

- Finding the highest student marks.
- Finding the most expensive product.
- Finding maximum temperature.
- Finding the highest score in a game.

## **3.4&#x20;**`min()`

**Purpose:** Returns the smallest value.

```
prices = [500, 250, 750, 100, 350]print("Lowest price:", min(prices))
```

Output:

```
Lowest price: 100
```

**Real-world use cases:**

- Finding the cheapest product.
- Finding minimum marks.
- Finding minimum temperature.
- Finding the shortest delivery time.

## **3.5&#x20;**`sum()`

**Purpose:** Calculates the total of numerical elements.

```
marks = [80, 75, 90, 85, 70]total = sum(marks)print("Total marks:", total)
```

Output:

```
Total marks: 400
```

**Real-world use cases:**

- Calculating total marks.
- Calculating shopping bills.
- Calculating monthly expenses.
- Calculating total sales.

## **3.6&#x20;**`pow()`

**Purpose:** Calculates the power of a number.

```
print(pow(2, 3))print(pow(5, 2))print(pow(10, 3))
```

Output:

```
8
25
1000
```

Equivalent to:

```
2 ** 3
```

**Real-world use cases:**

- Calculating area and volume.
- Mathematical computations.
- Scientific calculations.
- Compound interest calculations.

## **3.7&#x20;**`divmod()`

**Purpose:** Returns quotient and remainder together.

```
result = divmod(17, 5)print(result)print("Quotient:", result[0])print("Remainder:", result[1])
```

Output:

```
(3, 2)
Quotient: 3
Remainder: 2
```

**Real-world use cases:**

- Converting seconds into minutes and seconds.
- Dividing items into equal groups.
- Calculating page numbers.
- Splitting quantities into batches.

Practical example:

```
total_seconds = 125minutes, seconds = divmod(total_seconds, 60)print(minutes, "minutes", seconds, "seconds")
```

Output:

```
2 minutes 5 seconds
```

# **4. Sequence and Collection Functions**

These are particularly important when teaching Lists, Tuples, Sets, and Dictionaries.

## **4.1&#x20;**`len()`

**Purpose:** Returns the number of elements in a collection or characters in a string.

```
name = "Python"numbers = [10, 20, 30, 40]student = {"name": "Rahul", "age": 21}print(len(name))print(len(numbers))print(len(student))
```

Output:

```
6
4
2
```

**Real-world use cases:**

- Counting students.
- Counting characters in a password.
- Finding the number of products in a cart.
- Counting records in a collection.

Example – Password length validation:

```
password = input("Enter password: ")if len(password) >= 8:    print("Valid password length")else:    print("Password must contain at least 8 characters")
```

## **4.2&#x20;**`range()`

**Purpose:** Generates a sequence of integers, commonly used with loops.

**Syntax:**

```
range(start, stop, step)
```

Examples:

```
print(list(range(5)))print(list(range(1, 6)))print(list(range(2, 11, 2)))
```

Output:

```
[0, 1, 2, 3, 4]
[1, 2, 3, 4, 5]
[2, 4, 6, 8, 10]
```

**Important:** The stop value is excluded.

**Real-world use cases:**

- Generating roll numbers.
- Repeating a task a fixed number of times.
- Generating multiplication tables.
- Processing records by index.

Example – Multiplication table:

```
number = 5for i in range(1, 11):    print(number, "x", i, "=", number * i)
```

## **4.3&#x20;**`sorted()`

**Purpose:** Returns a new sorted list without modifying the original iterable.

```
marks = [78, 45, 90, 65, 85]print(sorted(marks))print(sorted(marks, reverse=True))print("Original:", marks)
```

Output:

```
[45, 65, 78, 85, 90]
[90, 85, 78, 65, 45]
Original: [78, 45, 90, 65, 85]
```

**Real-world use cases:**

- Ranking students by marks.
- Sorting product prices.
- Sorting employee salaries.
- Displaying names alphabetically.

Example – Student ranking:

```
marks = [78, 92, 65, 88, 95]ranking = sorted(marks, reverse=True)print("Student ranking:", ranking)
```

## **4.4&#x20;**`reversed()`

**Purpose:** Returns an iterator that provides elements in reverse order.

```
numbers = [10, 20, 30, 40]print(list(reversed(numbers)))
```

Output:

```
[40, 30, 20, 10]
```

**Real-world use cases:**

- Displaying recent records first.
- Reversing a sequence.
- Processing data from last to first.

Example:

```
activities = ["Login", "View Profile", "Logout"]for activity in reversed(activities):    print(activity)
```

## **4.5&#x20;**`enumerate()`

**Purpose:** Provides both index and value while iterating over a collection.

**Syntax:**

```
enumerate(iterable, start=0)
```

Example:

```
subjects = ["Python", "Java", "C++"]for index, subject in enumerate(subjects):    print(index, subject)
```

Output:

```
0 Python
1 Java
2 C++
```

Start indexing from 1:

```
for index, subject in enumerate(subjects, start=1):    print(index, subject)
```

Output:

```
1 Python
2 Java
3 C++
```

**Real-world use cases:**

- Displaying numbered menus.
- Displaying student lists with serial numbers.
- Generating question numbers.
- Tracking positions of elements.

## **4.6&#x20;**`zip()`

**Purpose:** Combines multiple iterables element by element.

Example:

```
names = ["Rahul", "Amit", "Priya"]marks = [85, 90, 95]result = list(zip(names, marks))print(result)
```

Output:

```
[('Rahul', 85), ('Amit', 90), ('Priya', 95)]
```

Practical example – Student marksheet:

```
names = ["Rahul", "Amit", "Priya"]marks = [85, 90, 95]for name, mark in zip(names, marks):    print(name, "scored", mark)
```

Output:

```
Rahul scored 85
Amit scored 90
Priya scored 95
```

**Real-world use cases:**

- Combining student names and marks.
- Combining product names and prices.
- Combining employee names and salaries.
- Processing multiple related lists.

Note: By default, `zip()` stops when the shortest iterable ends.

## **4.7&#x20;**`all()`

**Purpose:** Returns `True` if all elements are true.

```
values = [True, True, True]print(all(values))
```

Output:

```
True
```

Practical example – Check whether all students passed:

```
marks = [75, 80, 65, 90, 55]result = all(mark >= 40 for mark in marks)print("All passed:", result)
```

Output:

```
All passed: True
```

**Real-world use cases:**

- Checking whether all students passed.
- Checking whether all required fields are filled.
- Validating all conditions in a form.

## **4.8&#x20;**`any()`

**Purpose:** Returns `True` if at least one element is true.

```
values = [False, False, True]print(any(values))
```

Output:

```
True
```

Practical example – Check whether any student failed:

```
marks = [75, 80, 35, 90, 55]failed = any(mark < 40 for mark in marks)print("Any student failed:", failed)
```

Output:

```
Any student failed: True
```

**Real-world use cases:**

- Checking whether any student failed.
- Checking whether any product is out of stock.
- Checking whether at least one condition is satisfied.

## **4.9&#x20;**`map()`

**Purpose:** Applies a function to every element of an iterable.

**Syntax:**

```
map(function, iterable)
```

Example:

```
numbers = [1, 2, 3, 4]result = list(map(lambda x: x * 2, numbers))print(result)
```

Output:

```
[2, 4, 6, 8]
```

Practical example – Convert marks into grades:

```
marks = [85, 35, 65, 90]grades = list(map(    lambda mark: "Pass" if mark >= 40 else "Fail",    marks))print(grades)
```

Output:

```
['Pass', 'Fail', 'Pass', 'Pass']
```

**Real-world use cases:**

- Converting data types.
- Calculating tax for multiple products.
- Applying discounts to product prices.
- Processing student marks.

## **4.10&#x20;**`filter()`

**Purpose:** Filters elements based on a condition.

**Syntax:**

```
filter(function, iterable)
```

Example:

```
numbers = [10, 15, 20, 25, 30]result = list(filter(lambda x: x % 2 == 0, numbers))print(result)
```

Output:

```
[10, 20, 30]
```

Practical example – Find students who passed:

```
marks = [85, 35, 65, 25, 90]passed = list(filter(lambda mark: mark >= 40, marks))print(passed)
```

Output:

```
[85, 65, 90]
```

**Real-world use cases:**

- Finding eligible students.
- Filtering products based on price.
- Finding employees with salaries above a threshold.
- Filtering active users.

# **5. String and Character Functions**

These are built-in functions and commonly used string methods. Students should understand the difference.

## **5.1&#x20;**`ord()`

**Purpose:** Returns the Unicode code point of a character.

```
print(ord('A'))print(ord('a'))print(ord('0'))
```

Output:

```
65
97
48
```

**Use cases:** Character encoding, understanding ASCII-compatible character values, and basic cryptography exercises.

## **5.2&#x20;**`chr()`

**Purpose:** Converts a Unicode code point into its corresponding character.

```
print(chr(65))print(chr(97))print(chr(48))
```

Output:

```
A
a
0
```

**Use cases:** Character encoding exercises and generating characters programmatically.

## **5.3 Common String Methods**

| Method         | Purpose                                   | Example                           | Output          |
| -------------- | ----------------------------------------- | --------------------------------- | --------------- |
| `upper()`      | Converts to uppercase                     | `"python".upper()`                | `PYTHON`        |
| `lower()`      | Converts to lowercase                     | `"PYTHON".lower()`                | `python`        |
| `title()`      | Capitalizes each word                     | `"hello world".title()`           | `Hello World`   |
| `capitalize()` | Capitalizes first character               | `"python".capitalize()`           | `Python`        |
| `strip()`      | Removes surrounding whitespace            | `" hi ".strip()`                  | `hi`            |
| `replace()`    | Replaces text                             | `"Java".replace("Java","Python")` | `Python`        |
| `split()`      | Splits string into a list                 | `"A,B,C".split(",")`              | `['A','B','C']` |
| `join()`       | Joins strings                             | `"-".join(["A","B"])`             | `A-B`           |
| `find()`       | Finds substring position                  | `"Python".find("th")`             | `2`             |
| `startswith()` | Checks starting text                      | `"Python".startswith("Py")`       | `True`          |
| `endswith()`   | Checks ending text                        | `"Python".endswith("on")`         | `True`          |
| `isdigit()`    | Checks whether all characters are digits  | `"123".isdigit()`                 | `True`          |
| `isalpha()`    | Checks whether all characters are letters | `"Hello".isalpha()`               | `True`          |
| `isalnum()`    | Checks letters and digits only            | `"A123".isalnum()`                | `True`          |

Practical example – Clean user input:

```
email = input("Enter email: ")email = email.strip().lower()print("Processed email:", email)
```

If the user enters:

```
  STUDENT@GMAIL.COM
```

Output:

```
Processed email: student@gmail.com
```

# **6. Type Checking and Object Inspection Functions**

## **6.1&#x20;**`type()`

**Purpose:** Identifies the data type of a value.

```
a = 100b = 10.5c = "Python"d = [1, 2, 3]print(type(a))print(type(b))print(type(c))print(type(d))
```

Output:

```
<class 'int'>
<class 'float'>
<class 'str'>
<class 'list'>
```

**Use cases:**

- Debugging programs.
- Understanding user input.
- Verifying data types.
- Learning Python data structures.

## **6.2&#x20;**`isinstance()`

**Purpose:** Checks whether an object belongs to a particular type or class.

```
age = 21print(isinstance(age, int))print(isinstance(age, str))
```

Output:

```
True
False
```

**Real-world use case:** Input validation.

```
marks = 85if isinstance(marks, (int, float)):    print("Valid marks type")else:    print("Invalid marks type")
```

## **6.3&#x20;**`id()`

**Purpose:** Returns the identity of an object.

```
a = [10, 20, 30]b = aprint(id(a))print(id(b))
```

Both values will be identical because `a` and `b` refer to the same list object.

**Use cases:**

- Understanding references.
- Learning mutable and immutable objects.
- Debugging object identity.

## **6.4&#x20;**`help()`

**Purpose:** Displays documentation about a function, class, or module.

```
help(print)help(str)help(list)
```

**Use cases:**

- Learning unfamiliar functions.
- Exploring Python documentation directly.
- Understanding parameters and behavior.

## **6.5&#x20;**`dir()`

**Purpose:** Displays available attributes and methods of an object.

```
name = "Python"print(dir(name))
```

You will see methods such as:

```
upper
lower
split
replace
strip
startswith
endswith
```

**Use cases:**

- Exploring available methods.
- Understanding Python objects.
- Learning object-oriented programming.

# **7. File Handling Functions**

## **7.1&#x20;**`open()`

**Purpose:** Opens a file for reading, writing, or appending.

**Syntax:**

```
open(filename, mode)
```

| Mode | Purpose                               |
| ---- | ------------------------------------- |
| `r`  | Read                                  |
| `w`  | Write (overwrites existing content)   |
| `a`  | Append                                |
| `x`  | Create a new file; fails if it exists |
| `rb` | Read binary                           |
| `wb` | Write binary                          |

Example – Write into a file:

```
with open("student.txt", "w") as file:    file.write("Name: Rahul\n")    file.write("Marks: 85\n")
```

Example – Read from a file:

```
with open("student.txt", "r") as file:    content = file.read()print(content)
```

Output:

```
Name: Rahul
Marks: 85
```

**Real-world use cases:**

- Storing student records.
- Reading configuration files.
- Generating reports.
- Saving application logs.

# **8. Additional Useful Built-in Functions**

| Function     | Example               | Result / Purpose   |
| ------------ | --------------------- | ------------------ |
| `bin()`      | `bin(10)`             | `'0b1010'`         |
| `oct()`      | `oct(10)`             | `'0o12'`           |
| `hex()`      | `hex(255)`            | `'0xff'`           |
| `format()`   | `format(12.5, ".2f")` | `'12.50'`          |
| `hash()`     | `hash("Python")`      | Integer hash value |
| `callable()` | `callable(print)`     | `True`             |
| `iter()`     | `iter([1,2,3])`       | Creates iterator   |
| `next()`     | `next(iter([1,2,3]))` | `1`                |
| `list()`     | `list("ABC")`         | `['A','B','C']`    |
| `tuple()`    | `tuple([1,2])`        | `(1,2)`            |
| `set()`      | `set([1,1,2])`        | `{1,2}`            |
| `dict()`     | `dict(name="Rahul")`  | `{'name':'Rahul'}` |

# **9. Integrated Real-World Programs**

These programs combine multiple built-in functions to solve practical problems.

## **Program 1: Student Marks Analysis**

**Problem:** Accept marks of five students and display total, average, highest, lowest, and sorted marks.

```
marks = []for i in range(5):    mark = float(input(f"Enter marks of student {i+1}: "))    marks.append(mark)total = sum(marks)average = total / len(marks)highest = max(marks)lowest = min(marks)print("\n--- Student Marks Report ---")print("Total:", total)print("Average:", round(average, 2))print("Highest:", highest)print("Lowest:", lowest)print("Sorted Marks:", sorted(marks, reverse=True))
```

**Functions covered:** `input()`, `float()`, `range()`, `len()`, `sum()`, `max()`, `min()`, `round()`, `sorted()`, `print()`.

## **Program 2: Shopping Bill Calculator**

**Problem:** Accept product prices and calculate the total bill, maximum price, minimum price, and average price.

```
prices = []n = int(input("Enter number of products: "))for i in range(n):    price = float(input("Enter product price: "))    prices.append(price)print("\n--- Shopping Bill ---")print("Total:", round(sum(prices), 2))print("Highest Price:", max(prices))print("Lowest Price:", min(prices))print("Average Price:", round(sum(prices) / len(prices), 2))
```

## **Program 3: Employee Salary Analysis**

**Problem:** Given a list of salaries, identify employees earning above ₹30,000 and display salaries in descending order.

```
salaries = [25000, 45000, 32000, 55000, 28000]eligible = list(filter(lambda salary: salary > 30000, salaries))print("All Salaries:", salaries)print("Eligible Salaries:", eligible)print("Descending Order:", sorted(salaries, reverse=True))print("Highest Salary:", max(salaries))
```

Output:

```
All Salaries: [25000, 45000, 32000, 55000, 28000]
Eligible Salaries: [45000, 32000, 55000]
Descending Order: [55000, 45000, 32000, 28000, 25000]
Highest Salary: 55000
```

## **Program 4: Username Validation**

**Problem:** Accept a username and check whether it contains at least five characters and only letters and numbers.

```
username = input("Enter username: ").strip()if len(username) >= 5 and username.isalnum():    print("Valid username")else:    print("Invalid username")
```

# **10. Classroom Practice Questions**

| Sr. No. | Problem Statement                                           | Functions to Practice          |
| ------- | ----------------------------------------------------------- | ------------------------------ |
| 1       | Accept three numbers and find the largest number.           | `input()`, `int()`, `max()`    |
| 2       | Accept five numbers and calculate their sum and average.    | `sum()`, `len()`               |
| 3       | Accept a number and display its absolute value.             | `abs()`                        |
| 4       | Accept a decimal number and round it to two decimal places. | `round()`                      |
| 5       | Accept a student's name and display its character count.    | `input()`, `len()`             |
| 6       | Display numbers from 1 to 100.                              | `range()`                      |
| 7       | Sort student marks in descending order.                     | `sorted()`                     |
| 8       | Display student names with serial numbers.                  | `enumerate()`                  |
| 9       | Combine two lists containing names and marks.               | `zip()`                        |
| 10      | Find all even numbers from a list.                          | `filter()`                     |
| 11      | Convert all numbers in a list into their squares.           | `map()`                        |
| 12      | Check whether all students have passed.                     | `all()`                        |
| 13      | Check whether any student has failed.                       | `any()`                        |
| 14      | Convert a sentence into uppercase and lowercase.            | `upper()`, `lower()`           |
| 15      | Count vowels in a given string.                             | `len()`, loops, string methods |
| 16      | Convert seconds into minutes and remaining seconds.         | `divmod()`                     |
| 17      | Check whether the entered value is an integer.              | `type()`, `isinstance()`       |
| 18      | Store and retrieve student details from a text file.        | `open()`                       |

# **11. Recommended Learning Order**

| Phase                             | Functions / Methods                                     | When to Teach             |
| --------------------------------- | ------------------------------------------------------- | ------------------------- |
| 1. Basics                         | `print()`, `input()`, `type()`                          | Introduction              |
| 2. Type conversion                | `int()`, `float()`, `str()`, `bool()`                   | Data types                |
| 3. Mathematics                    | `abs()`, `round()`, `max()`, `min()`, `sum()`, `pow()`  | Operators                 |
| 4. Iteration                      | `range()`, `len()`, `enumerate()`                       | Loops                     |
| 5. Collections                    | `list()`, `tuple()`, `set()`, `dict()`, `sorted()`      | Data structures           |
| 6. String operations              | `upper()`, `lower()`, `strip()`, `split()`, `replace()` | Strings                   |
| 7. Advanced collection operations | `zip()`, `map()`, `filter()`, `all()`, `any()`          | Functions and collections |
| 8. File operations                | `open()`                                                | File handling             |
