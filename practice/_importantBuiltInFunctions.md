# **Most Commonly Used Python Built-in Functions**

Python provides several built-in functions that can be used directly without importing any external module.

Below is a categorized reference list useful for learning, and everyday Python programming.

## **1. Input and Output Functions**

| Function  | Description        | Example                  |
| --------- | ------------------ | ------------------------ |
| `print()` | Displays output    | `print("Hello")`         |
| `input()` | Accepts user input | `name = input("Name: ")` |

```
name = input("Enter your name: ")print("Welcome", name)
```

## **2. Type Conversion Functions**

| Function    | Description            | Example         | Output          |
| ----------- | ---------------------- | --------------- | --------------- |
| `int()`     | Converts to integer    | `int("10")`     | `10`            |
| `float()`   | Converts to decimal    | `float("10.5")` | `10.5`          |
| `str()`     | Converts to string     | `str(100)`      | `"100"`         |
| `bool()`    | Converts to Boolean    | `bool(1)`       | `True`          |
| `list()`    | Creates a list         | `list("ABC")`   | `['A','B','C']` |
| `tuple()`   | Creates a tuple        | `tuple([1,2])`  | `(1,2)`         |
| `set()`     | Creates a set          | `set([1,2,2])`  | `{1,2}`         |
| `dict()`    | Creates a dictionary   | `dict(a=1)`     | `{'a':1}`       |
| `complex()` | Creates complex number | `complex(2,3)`  | `(2+3j)`        |

## **3. Mathematical Functions**

| Function   | Description                    | Example            | Output   |
| ---------- | ------------------------------ | ------------------ | -------- |
| `abs()`    | Absolute value                 | `abs(-10)`         | `10`     |
| `round()`  | Rounds a number                | `round(10.567, 2)` | `10.57`  |
| `pow()`    | Calculates power               | `pow(2, 3)`        | `8`      |
| `divmod()` | Returns quotient and remainder | `divmod(10, 3)`    | `(3, 1)` |
| `max()`    | Finds maximum                  | `max(10, 20, 30)`  | `30`     |
| `min()`    | Finds minimum                  | `min(10, 20, 30)`  | `10`     |
| `sum()`    | Calculates total               | `sum([1,2,3])`     | `6`      |

## **4. Sequence and Collection Functions**

| Function      | Description                                 | Example                              | Output              |
| ------------- | ------------------------------------------- | ------------------------------------ | ------------------- |
| `len()`       | Returns number of elements                  | `len([1,2,3])`                       | `3`                 |
| `range()`     | Generates a sequence of integers            | `list(range(5))`                     | `[0,1,2,3,4]`       |
| `sorted()`    | Returns sorted elements                     | `sorted([3,1,2])`                    | `[1,2,3]`           |
| `reversed()`  | Returns reverse iterator                    | `list(reversed([1,2,3]))`            | `[3,2,1]`           |
| `enumerate()` | Provides index and value                    | `list(enumerate(['A','B']))`         | `[(0,'A'),(1,'B')]` |
| `zip()`       | Combines multiple iterables                 | `list(zip([1,2],['A','B']))`         | `[(1,'A'),(2,'B')]` |
| `all()`       | Checks whether all elements are true        | `all([True,True])`                   | `True`              |
| `any()`       | Checks whether at least one element is true | `any([False,True])`                  | `True`              |
| `map()`       | Applies a function to elements              | `list(map(str,[1,2]))`               | `['1','2']`         |
| `filter()`    | Filters elements based on condition         | `list(filter(lambda x:x>2,[1,2,3]))` | `[3]`               |

## **5. String-Related Built-in Functions**

| Function  | Description                               | Example         | Output      |
| --------- | ----------------------------------------- | --------------- | ----------- |
| `ord()`   | Returns Unicode code point                | `ord('A')`      | `65`        |
| `chr()`   | Returns character from Unicode code point | `chr(65)`       | `'A'`       |
| `ascii()` | Returns escaped representation            | `ascii('é')`    | `"'\\xe9'"` |
| `repr()`  | Returns official string representation    | `repr("Hello")` | `"'Hello'"` |

**Important:** Functions like `upper()`, `lower()`, `strip()`, `replace()`, `split()`, and `join()` are commonly used for strings, but they are string methods, not built-in functions.

Example:

```
text = "  Hello Python  "print(text.upper())print(text.lower())print(text.strip())print(text.replace("Python", "World"))print(text.split())
```

## **6. Object and Type Inspection Functions**

| Function       | Description                       | Example                       |
| -------------- | --------------------------------- | ----------------------------- |
| `type()`       | Returns data type                 | `type(10)`                    |
| `isinstance()` | Checks object type                | `isinstance(10, int)`         |
| `id()`         | Returns object identity           | `id(10)`                      |
| `dir()`        | Lists available attributes        | `dir(str)`                    |
| `help()`       | Displays documentation            | `help(print)`                 |
| `callable()`   | Checks whether object is callable | `callable(print)`             |
| `hasattr()`    | Checks whether attribute exists   | `hasattr("Hello", "upper")`   |
| `getattr()`    | Gets an object's attribute        | `getattr("Hello", "upper")`   |
| `setattr()`    | Sets an object's attribute        | `setattr(obj, "name", "ABC")` |
| `delattr()`    | Deletes an object's attribute     | `delattr(obj, "name")`        |

## **7. Iteration and Functional Programming**

| Function      | Description                | Example                 |
| ------------- | -------------------------- | ----------------------- |
| `iter()`      | Creates an iterator        | `iter([1,2,3])`         |
| `next()`      | Gets next iterator element | `next(iter([1,2,3]))`   |
| `map()`       | Transforms elements        | `map(str, [1,2,3])`     |
| `filter()`    | Filters elements           | `filter(bool, [0,1,2])` |
| `enumerate()` | Adds indexes               | `enumerate(['A','B'])`  |
| `zip()`       | Combines iterables         | `zip([1,2], [3,4])`     |

## **8. File Handling Functions**

| Function | Description  | Example                 |
| -------- | ------------ | ----------------------- |
| `open()` | Opens a file | `open("data.txt", "r")` |

Example:

```
file = open("data.txt", "w")file.write("Hello Python")file.close()
```

Recommended approach:

```
with open("data.txt", "r") as file:    content = file.read()    print(content)
```

## **9. Important Advanced Built-in Functions**

| Function         | Description                                                      |
| ---------------- | ---------------------------------------------------------------- |
| `lambda`         | Creates an anonymous function (keyword, not a built-in function) |
| `eval()`         | Evaluates a Python expression                                    |
| `exec()`         | Executes Python code dynamically                                 |
| `compile()`      | Compiles source code                                             |
| `globals()`      | Returns global symbol table                                      |
| `locals()`       | Returns local symbol table                                       |
| `vars()`         | Returns object's `__dict__` or local namespace                   |
| `super()`        | Accesses parent class functionality                              |
| `property()`     | Creates managed attributes                                       |
| `staticmethod()` | Defines a static method                                          |
| `classmethod()`  | Defines a class method                                           |
| `object()`       | Creates a base object                                            |
| `hash()`         | Returns hash value                                               |
| `format()`       | Formats a value                                                  |
| `bin()`          | Converts integer to binary                                       |
| `oct()`          | Converts integer to octal                                        |
| `hex()`          | Converts integer to hexadecimal                                  |

Be careful with `eval()` and `exec()` when handling user input because they can execute arbitrary code.

## **10. Top 25 Python Built-in Functions to Learn First**

For beginners, I recommend teaching these first:

| Sr. No. | Function      | Priority  |
| ------- | ------------- | --------- |
| 1       | `print()`     | Essential |
| 2       | `input()`     | Essential |
| 3       | `type()`      | Essential |
| 4       | `int()`       | Essential |
| 5       | `float()`     | Essential |
| 6       | `str()`       | Essential |
| 7       | `bool()`      | Essential |
| 8       | `len()`       | Essential |
| 9       | `range()`     | Essential |
| 10      | `sum()`       | Essential |
| 11      | `max()`       | Essential |
| 12      | `min()`       | Essential |
| 13      | `abs()`       | Essential |
| 14      | `round()`     | Essential |
| 15      | `sorted()`    | Essential |
| 16      | `list()`      | Essential |
| 17      | `tuple()`     | Essential |
| 18      | `set()`       | Essential |
| 19      | `dict()`      | Essential |
| 20      | `enumerate()` | Important |
| 21      | `zip()`       | Important |
| 22      | `map()`       | Important |
| 23      | `filter()`    | Important |
| 24      | `all()`       | Important |
| 25      | `any()`       | Important |
