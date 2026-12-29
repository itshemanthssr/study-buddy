title: "Python OOP (Part 2), Exception Handling, File Handling & JSON Serialization"
source_file: "OOP -2.pdf"
date_range: "2026-02-05 to 2026-02-23"
total_pages: 32
topics:

* Encapsulation with @property and Setter Decorators

* The Built-in object Class and Dunder Methods

* Operator Overloading (Arithmetic and Relational)

* Inheritance, Types of Inheritance, and MRO

* Method Overriding, super(), and Constructor Chaining

* Polymorphism and Method Overloading in Python

* Abstraction (abc Module, ABC, @abstractmethod, Concrete Classes)

* Errors and Exception Handling (try, except, else, finally, raise, Custom Exceptions)

* File Handling (Modes, Context Managers, Raw Strings, seek)

* JSON Serialization and Deserialization

# Python OOP (Part 2), Exception Handling, File Handling & JSON Serialization

## 1. Achieving Encapsulation Using `@property`

> **Source:** `OOP -2.pdf`, Pages 1–2 | **Dates:** 5–6 Feb 2026

### Decorators for Encapsulation

* **`@property`:** A decorator that lets a method behave like an attribute, turning it into a **getter**.

* **`@<property>.setter`:** A decorator that defines the **setter** for the same property, allowing value assignment like a regular variable while indirectly invoking a method.

### Syntax

```
class ClassName:
    def __init__(self, value):
        self.__var = value

    @property  # Getter method via decorator
    def var(self):
        return self.__var

    @var.setter  # @<property_name>.setter
    def var(self, new_value):
        self.__var = new_value

```

### Rules & Key Principles

* **Ordering:** The getter **MUST** come first; the setter **MUST** appear after the getter. Python allows setting a value only if the user can access (get) it—a setter can only work on its corresponding getter property.

* **Definition vs. Action:** A getter defines a property; a setter works on that property.

* **Naming:**

  * Any method accessing private variables is a **getter method**; any method modifying them is a **setter method**.

  * The setter method name **MUST** match the getter method name, though it does not necessarily have to match the underlying private variable name.

### Benefits of `@property` Over Conventional Getters/Setters

* Provides attribute-like access with method-level control (looks like an attribute, works like a method).

* Changing method names in a conventional approach can break the entire codebase; the decorator approach is more scalable and keeps code unbroken when requirements change.

* Simplifies usage to look like standard variable access and modification:

```
print(instanceref.variable_name)         # Accessing (calls getter)
instanceref.variable_name = new_value    # Modification (calls setter)

```

## 2. The `object` Class & Dunder Methods

> **Source:** `OOP -2.pdf`, Pages 3–6 | **Date:** 11 Feb 2026

### The Built-in `object` Class

* In Python, every class automatically inherits from the built-in **`object` class** (the root base class of ALL Python classes).

* It provides useful default methods called **dunder methods** (double underscore: `__method__`).

* Even an empty class inherits default behaviors such as printing and comparison.

### Important Dunder Methods

| Method | Purpose | Default Behavior / Notes | 
| ----- | ----- | ----- | 
| `__new__(cls)` | Creates and returns an empty instance/object; controls object creation. | Uses `object.__new__` to allocate memory for the instance. | 
| `__init__(self)` | Initializes instance variables/attributes. | Does nothing by default unless overridden. | 
| `__str__(self)` | Controls what `print(obj)` / `str(obj)` shows in the console ("pretty print"). | Prints memory address: `<__main__.ClassName object at 0x...>`. | 
| `__repr__(self)` | Returns an unambiguous, official string representation for debugging. | Same as `__str__` by default. Invoked by `repr(obj)`, printing collections of objects, or inspecting an instance. | 
| `__eq__(self, other)` | Defines `obj1 == obj2` equality. **Must always return a `bool`.** | Compares object identity (`id(obj)`), not values. Override to compare values. | 
| `__hash__(self)` | Returns a unique integer hash value (used in `set` and `dict`). | Returns a unique `int` per object. Invoked via `hash(obj)` or `obj.__hash__()`. | 

### Object Creation Flow (`__new__` & `__init__`)

```
class Demo:
    def __new__(cls):
        return object.__new__(cls)

    def __init__(self):
        print("Inside Constructor")

obj1 = Demo()
# Internally invoked when an instance is created:
# 1. obj1 = object.__new__(Demo)
# 2. Demo.__init__(obj1)
print(obj1)

```

### Overriding `__eq__` for Value Comparison

```
class X:
    def __init__(self, val):
        self.val = val

class Y:
    def __init__(self, val):
        self.val = val

    def __eq__(self, num):
        return self.val == num.val

a, b = X(0), X(0)
c, d = Y(0), Y(0)

print(a == b)            # False (compares identity: id(a) == id(b))
print(X.__eq__(a, b))    # NotImplemented / False
print(c == d)            # True (compares self.val == num.val)
print(id(c) == id(d))    # False

```

### `isinstance(obj, ClassName)`

* Built-in function returning a `bool` indicating whether `obj` belongs to `ClassName`.

## 3. Operator Overloading

> **Source:** `OOP -2.pdf`, Pages 6–8 | **Date:** 12 Feb 2026

### Concept

* **Operator Overloading:** The ability to change the behavior of an operator (`+`, `-`, `*`, etc.) in a user-defined class using dunder methods.

* In built-in classes (`int`, `float`, `list`, etc.), these dunder methods are already overridden and invoked automatically.

* **All datatypes are classes** (`type()` returns `<class 'ClassName'>`).

### 1. Arithmetic Operators

* Work by calling dunder methods and returning values.

* **NOT** defined in the base `object` class.

* Equivalent invocation: `a.__method__(b)` or `ClassName.__method__(a, b)`.

| Operator | Dunder Method | 
| ----- | ----- | 
| `+` | `a.__add__(b)` | 
| `-` | `a.__sub__(b)` | 
| `*` | `a.__mul__(b)` | 
| `%` | `a.__mod__(b)` | 
| `/` | `a.__truediv__(b)` | 
| `//` | `a.__floordiv__(b)` | 

```
class X:
    def __init__(self, val):
        self.val = val

a, b = X(1), X(2)
# print(a + b)  # Raises TypeError

class Y:
    def __init__(self, val):
        self.val = val

    def __add__(self, other):
        return self.val + other.val

c, d = Y(3), Y(4)
print(c + d)            # 7
print(int.__add__(2, 3))  # 5 (uses built-in __add__ in int class)

```

### 2. Relational Operators

* Work by calling dunder methods and returning `bool` values.

* Inherited by default from the `object` class (built-in for all user-defined classes and objects).

| Operator | Dunder Method | 
| ----- | ----- | 
| `>` | `__gt__` | 
| `<` | `__lt__` | 
| `==` | `__eq__` | 
| `>=` | `__ge__` | 
| `<=` | `__le__` | 
| `!=` | `__ne__` | 

## 4. Inheritance & Method Resolution Order (MRO)

> **Source:** `OOP -2.pdf`, Pages 8–11 | **Dates:** 12–13 Feb 2026

### Definition

* **Inheritance:** The process of one class acquiring the properties (variables and functions) of another class.

* Also known as an **"IS-A Relationship"**.

  * **Base Class (Parent / Superclass):** The class sharing its properties.

  * **Derived Class (Child / Subclass):** The class acquiring those properties.

* **Note:** If class `B` does NOT inherit from class `A` and an object of `B` tries to access an attribute/method of `A`, Python raises an `AttributeError`.

```
class SuperClassName:
    pass

class SubClassName(SuperClassName):
    pass

```

### Advantages of Inheritance

1. **Code Reusability:** Reuses parent class code instead of rewriting it in the child class.

2. **Logical Class Hierarchy:** Organizes code in a structured, hierarchical manner.

3. **Extensibility:** Child classes can override parent methods to provide new functionality.

### Five Types of Inheritance

1. **Single-Level Inheritance:** 1 subclass inheriting from 1 superclass (`Derived Class -> Base Class`).

2. **Multi-Level Inheritance:** Combination of 2 or more single inheritances (`Child Class 2 -> Child Class 1 -> Base Class`).

3. **Hierarchical Inheritance:** 1 superclass with 2 or more subclasses.

4. **Multiple Inheritance:** 1 subclass inheriting from 2 or more superclasses (e.g., `PC` inheriting from `CPU, RAM, STORAGE, GPU`; `FullStackDev` inheriting from `FrontEndDev, BackEndDev, Tester`).

5. **Hybrid Inheritance (Diamond Situation):** Combination of multiple and hierarchical inheritance.

```
flowchart TD
    E["Employee"] --> FE["FrontendDev"]
    E --> BE["BackendDev"]
    FE --> FS["FullStackDev"]
    BE --> FS

```

### Method Resolution Order (MRO)

* The order in which Python searches classes to locate an attribute or method.

* Crucial when multiple inheritance paths exist and superclasses define the same attribute or method name: Python executes the version from the first matching class in the MRO.

* **Inspection:** `ClassName.mro()` or `print(ClassName.mro())`.

* **Order of base classes matters:**

  * `class FullStackDev(FrontendDev, BackendDev)` $\rightarrow$ MRO: `FullStackDev`, `FrontendDev`, `BackendDev`, `Employee`

  * `class FullStackDev(BackendDev, FrontendDev)` $\rightarrow$ MRO: `FullStackDev`, `BackendDev`, `FrontendDev`, `Employee`

## 5. Method Overriding, `super()`, & Constructor Chaining

> **Source:** `OOP -2.pdf`, Pages 11–13 | **Date:** 13 Feb 2026

### Method Overriding

* Defining a method in a child class with the **same name and parameters** as a method in the parent class.

* At runtime, the child class's method replaces (overrides) the parent class's method.

* **Requirement:** Inheritance is mandatory to achieve method overriding.

* **Benefits:**

  * Specializes/alters parent method behavior without modifying the original code.

  * Supports **Runtime Polymorphism**.

```
class SuperClassName:
    def method_name(self):
        pass  # initial code

class SubClassName(SuperClassName):
    def method_name(self):  # overriding method
        pass  # new code

```

### `super()` Built-in Function

* Calls parent class methods from within child class methods.

* **Syntax:** `super().method_name(args)`

* **Used in 2 situations:**

  1. **Method Overriding:** Extending parent logic rather than completely discarding it.

  2. **Constructor Chaining:** Invoking the parent class's `__init__()` from the child's `__init__()`.

### Constructor Chaining

* Because `__init__` is a special method, overriding it in a child class stops the parent class's initialization from running automatically.

* To restore parent initialization, call `super().__init__()` inside the child's `__init__()`.

* **Rules:**

  * When a child class constructor is **present**, the parent constructor is **NOT** called automatically.

  * When a child class constructor is **absent**, the parent constructor **IS** called by default.

## 6. Polymorphism

> **Source:** `OOP -2.pdf`, Page 14 | **Date:** 14 Feb 2026

* **Definition:** Calling the same method name on different objects, where the method exhibits different behaviors depending on the object's type.

* Allows writing generic code while letting individual objects decide how to behave.

* **Method Overriding** enables polymorphism in Python.

* **Method Overloading in Python:**

  * Conventional method overloading (multiple methods in the same class with the same name but different parameters) **does NOT strictly exist** in Python, though it can be simulated.

  * If multiple methods with the same name are defined in a single Python class, only the **latest definition** counts.

## 7. Abstraction

> **Source:** `OOP -2.pdf`, Pages 15–17 | **Dates:** 14–16 Feb 2026

### Core Concepts

* **Abstraction:** Defining required behavior without providing implementation, forcing subclasses to implement it.

* **Abstract Class (Incomplete Class):**

  * Incomplete by design; meant **ONLY for inheritance** and **CANNOT be instantiated** (object creation is not possible).

  * Contains 1 or more abstract methods.

* **`abc` vs. `ABC`:**

  * `abc`: Built-in module providing infrastructure for creating abstract base classes.

  * `ABC`: Built-in class (`from abc import ABC, abstractmethod`) that enables abstraction.

* **Steps to Create an Abstract Class:**

  1. Inherit from `ABC`.

  2. Include at least 1 method decorated with `@abstractmethod`.

### Abstract Methods vs. Concrete Classes & Methods

* **Abstract Method:** Declared in an abstract class with `@abstractmethod` and no implementation body. Use `pass` or ellipsis (`...` — a built-in object indicating an intentionally skipped implementation to be filled in later).

* **Concrete Class:** A subclass that implements **ALL** inherited abstract methods; can be instantiated.

* **Concrete Methods:** Methods with complete implementations; can exist in both abstract and concrete classes with no enforcement to override.

### Contract of Abstraction

* If a subclass inherits from an abstract superclass containing `n` abstract methods, it **MUST override all `n` abstract methods**; otherwise, the subclass also remains an abstract class.

* **Analogy:** Abstract classes are like masters with lofty ideals (incomplete methods) to be realized by their disciples (subclasses overriding methods); one cannot claim to be a worthy disciple until they have realized *all* of their master's ideals.

## 8. Errors & Exception Handling

> **Source:** `OOP -2.pdf`, Pages 17–27 | **Dates:** 16–18 Feb 2026

### Types of Errors

1. **Syntax Errors:** Caused by invalid Python syntax (e.g., `name = python` missing quotes).

2. **Runtime Errors (Exceptions):** Occur during program execution.

   * **Causes:** User input, programming logic, or memory issues (e.g., OOM).

   * Example: `ZeroDivisionError: division by zero`.

### Execution Flow & Exception Handling

* **Normal Flow:** All statements execute as per conditions and produce expected output.

* **Abnormal Flow:** A runtime error occurs and immediately terminates the program prematurely without executing remaining lines.

* **Exception:** An unexpected and unwanted event that disrupts the normal flow of a program.

* **Exception Handling:** Not repairing the error, but providing an alternate/fallback path to prevent abrupt termination (**graceful handling**).

* **Default Exception Handling:** Every exception type has a corresponding class; when raised, the Python VM creates the exception object and searches for handling code. If none exists, it abruptly terminates and prints details to the console.

### Exception Hierarchy

```
flowchart BT
    ZeroDivisionError --> ArithmeticError
    FloatingPointError --> ArithmeticError
    OverflowError --> ArithmeticError
    FileNotFoundError --> OSError
    KeyError --> LookupError
    IndexError --> LookupError
    ArithmeticError --> StandardError
    AssertionError --> StandardError
    OSError --> StandardError
    TypeError --> StandardError
    LookupError --> StandardError
    ValueError --> StandardError
    NameError --> StandardError
    StandardError --> Exception
    Exception --> BaseException

```

*(Note: In Python 3, `StandardError` was merged directly into `Exception`, though it is shown here as in the source notes.)*

### `try-except` Approaches

* `try`: Contains code that may raise an exception. **Must** be immediately followed by `except` (or `finally`).

* `except`: Contains fallback/handling code executed only if an exception occurs in `try`.

#### Approach 1 & 2: Specific Exception & Exception Reference (`as`)

```
try:
    print(5 / 0)
except ZeroDivisionError as e:
    print(f"Exception raised: {e}")  # Exception raised: division by zero

```

#### Approach 3: Multiple `except` Blocks (1 per Exception Type)

```
try:
    a = int(input('Enter a no.: '))
    b = int(input('Enter another no.: '))
    print(a / b)
except ZeroDivisionError as e:
    print(f"Handled exception, it was: {e}")
except ValueError as v:
    print(f"Handled exception, it was: {v}")

```

#### Approach 4: Single `except` Block for Multiple Exceptions (Tuple)

```
try:
    a = int(input('Enter a no.: '))
    b = int(input('Enter another no.: '))
    print(a / b)
except (ZeroDivisionError, NameError, ValueError) as e:
    print(f"Handled exception, it was: {e}")

```

#### Approach 5: General `Exception` Class

```
try:
    a = int(input('Enter a no.: '))
    b = int(input('Enter another no.: '))
    print(a / b)
except Exception as e:
    print(f"Handled exception, it was: {e}")

```

#### Default (Catch-All) `except` Block

* A bare `except:` catches any exception not handled above.

* **Rule:** It **must be placed last**; placing a named `except` after a catch-all raises `SyntaxError: default 'except:' must be last`.

### `else` and `finally` Blocks

* **`else`:** Placed after all `except` blocks; executes **only when no exceptions are raised** in `try`. Misplacing it raises `SyntaxError: invalid syntax`.

* **`finally`:** Executes **irrespective of whether an exception occurred or not**. Does not require `except`/`else` (can appear directly after `try`).

```
try:
    a = int(input('Enter a no.: '))
    b = int(input('Enter another no.: '))
    print(a / b)
except ZeroDivisionError:
    print("Handled exception, it was ZeroDivisionError")
except ValueError:
    print("Handled exception, it was ValueError")
except KeyError:
    print("Handled exception, it was KeyError")
except:
    print("Generic exception handled")
else:
    print("Code executed gracefully")
finally:
    print("Executes no matter what")

```

### The `raise` Keyword & Custom Exceptions

* `raise <ExceptionClassName>`: Explicitly invokes/raises a predefined or user-defined exception.

* **Steps to Define a Custom Exception:**

  1. Create a class inheriting from `Exception`.

  2. Raise it with a custom message on an unfavorable condition and handle it with `try-except`.

```
class SomeException(Exception):
    ...

class RandomClass:
    def __init__(self):
        ...

    def a_num(self, num):
        if num < 0:
            raise SomeException('num should be >= 0!')

an_obj = RandomClass()
an_obj.a_num(-1)

```

## 9. File Handling

> **Source:** `OOP -2.pdf`, Pages 28–31 | **Dates:** 19–23 Feb 2026

### Overview

* Process of writing data into and reading data from files.

* **File Types:**

  * **Text files:** e.g., `.txt`

  * **Binary files:** Audio, video, images (`.mp3`, `.m4a`, `.jpeg`, etc.)

### Core Functions & Raw Strings

* `open('file_name/path', 'operation_mode')`: Locates the file, opens a communication channel, and returns a file object.

* `close()`: Disconnects the program from the file.

* `with` statement: Opens a file, assigns it a variable name, and **automatically closes it**.

* `read()`: Fetches data from a file into Python and returns it as a `str`.

* `seek(offset)`: Moves the file cursor to a specific index/offset position (e.g., `file_obj.seek(0)`).

* **Raw String (`r"..."` / `r'...'`):** Prevents backslashes from being treated as escape characters; commonly used for file paths.

### File Open Modes

| Mode | Name | Behavior if File Exists | Behavior if File Does Not Exist | 
| ----- | ----- | ----- | ----- | 
| `'r'` | Read-only | Opens in read mode. | Raises `FileNotFoundError`. | 
| `'w'` | Write | Opens in write mode; **OVERWRITES all existing data**. | Creates a new file. | 
| `'a'` | Append | Opens in write mode without overwriting; appends to end. | Creates a new file and opens in write mode. | 
| `'x'` | Exclusive | Raises `FileExistsError`. | Creates a new file. | 
| `'r+'` | Read & Write | Conventional read rules; supports `.read()` and `.write()`. | Raises `FileNotFoundError`. | 
| `'w+'` | Write & Read | Conventional write rules (overwrites). | Creates and writes to file. | 
| `'a+'` | Append & Read | Appends to EOF and allows reading (`'a'` rules apply). | Creates and writes to file. | 

```
try:
    with open(r'sample.txt', 'r') as f_obj:
        str_data = f_obj.read()
        print(str_data)
except FileNotFoundError as e:
    print(f"Gracefully handled: {e}")

```

## 10. JSON Serialization & Deserialization

> **Source:** `OOP -2.pdf`, Pages 31–32 | **Date:** 23 Feb 2026

### Definitions

* **Serialization (Encoding):** Converting a Python object into a format that can be stored or transmitted (**JSON** is most preferred).

* **Deserialization (Decoding):** Re-converting stored/transmitted data back into a Python object/data structure.

* **Why?** Files store plain text, while Python works with structured non-text objects (`int`, `float`, `list`, `dict`) that must be converted before saving.

### The `json` Module

* `json.dumps(obj)`: Converts a Python object into a JSON-formatted string.

* `json.loads(json_string)`: Converts a JSON-formatted string back into a Python object.

### Serialization / Deserialization Flow

```
flowchart LR
    A["Python Object / Structured Data"] -->|"json.dumps(obj) (Serialization / Encoding)"| B["JSON Parser (JSON-formatted string)"]
    B -->|"write(json_string)"| C["file.json"]
    C -->|"read(file.json)"| B
    B -->|"json.loads(json_string) (Deserialization / Decoding)"| A

```