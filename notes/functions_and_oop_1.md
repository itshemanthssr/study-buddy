title: "Python Functions, Architecture & OOP (Part 1)"
source_file: "Functions and OOP -1.pdf"
date_range: "2026-01-13 to 2026-02-04"
total_pages: 60
topics:

* Functions, Memory Model, and User-Defined Function Forms

* Packing, Unpacking, and Extended Iterable Unpacking

* Function Arguments (Positional, Keyword, \*args, kwargs, Default)

* zip(), Variable Scope (Local vs Global), and Nested Functions

* First-Class Functions, Aliasing, Higher-Order Functions, Closures, and Decorators

* Lambda Functions, map(), filter(), and Comprehensions (List, Set, Dict)

* Iterators and Generators (yield vs return)

* Python Execution Architecture, Modules, Packages, and Dunder Variables

* OOP Fundamentals (Classes, Objects, Memory Allocation, Class vs Instance Variables)

* Constructors (**init**), Methods (Class, Instance, Static), Access Specifiers, and Encapsulation

# Python Functions, Architecture & OOP (Part 1)

## 1. Functions Basics & Memory Model

> **Source:** `Functions and OOP -1.pdf`, Pages 1–3 | **Dates:** 13–14 Jan 2026

### Core Definitions

* **Function:** A reusable block of code that performs a specific task. It has a name, can accept arguments/parameters, and can return a value.

* **Two Types of Functions:**

  1. **Built-in / Pre-defined:** e.g., `print()`, `input()`, `eval()`, `type()`.

  2. **User-defined:** Created by the programmer using the `def` keyword.

* **Key Components:**

  * `def`: Keyword used to define a function.

  * `function_name`: Label pointing to the function object in memory.

  * `parameter(s)`: Placeholder variables inside parentheses to receive values.

  * `function body`: Indented lines of code performing the task (must contain a body; use `pass` for an empty body).

  * `return`: Keyword that returns a value from the function and **immediately stops** function execution.

  * `argument`: Actual value passed to the function during a function call.

* A function executes **only when called** and can be called any number of times.

### Working & Memory Layout

* Function implementation is stored in the **heap / function area**.

* A reference variable named after the function is stored in the **stack / main space** pointing to that implementation.

* **Without `()`:** Treated as a normal variable pointing to the function object.

* **With `()` (`function_name(args)`):** Invokes/executes the function.

### Four Forms of User-Defined Functions

1. **Without parameters & without return:**

   ```
   def hello():
       print("Hello")
   
   
   ```

2. **With parameters & without return:**

   ```
   def sum_nums(a, b):
       print(a + b)
   
   
   ```

3. **Without parameters & with return:**

   ```
   def hello():
       return "Hello"
   
   
   ```

4. **With parameters & with return:**

   ```
   def sum_nums(a, b):
       c = a + b
       return c
   
   
   ```

> **Note:** When a function returns a value, store it in a variable or pass it to `print()`.

## 2. Packing, Unpacking & Extended Iterable Unpacking

> **Source:** `Functions and OOP -1.pdf`, Pages 4–5

### Packing

Grouping multiple values into a single variable:

1. **Manual Packing:** Explicitly choosing the container (`l = [1, 2, 3]`, `t = (1, 2, 3)`, `s = {1, 2, 3}`).

2. **Implicit / Automatic Packing:** Omitting brackets causes Python to pack values into a **`tuple`** by default.

```
a = "Rick", "Astley"
print(a, type(a))  # ('Rick', 'Astley') <class 'tuple'>


```

### Unpacking

Extracting values from a sequence into individual variables. The number of variables **must match** the number of elements in the sequence.

```
l = (1, 2, 3)
a, b, c = l
print(a, b, c, sep="\n")  # 1 \n 2 \n 3

d = {1: 2, 2: 4, 3: 6}
x, y, z = d.values()  # 2, 4, 6
p, q, r = d           # 1, 2, 3 (keys unpacked by default)


```

### Extended Iterable Unpacking (`*`)

* Used when the exact number of elements is unknown.

* **Constraints:** Only **one** `*variable` is allowed; it may appear at the beginning, middle, or end.

* **Note:** The `*variable` always stores collected values in a **`list`**.

```
l = [1, 2, 3, 10, 20, 30]
*a, b, c = l
print(a, b, c, sep="\n")
# Output:
# [1, 2, 3, 10]
# 20
# 30


```

## 3. Types of Function Arguments

> **Source:** `Functions and OOP -1.pdf`, Pages 6–10

Python supports 4 argument types: **Positional**, **Keyword**, **Variable-Length (`*args`, `**kwargs`)**, and **Default**.

### 1. Positional Arguments

* Passed in the same order as parameters; count must match (`no. of params == no. of args`).

* Missing a required argument raises `TypeError`.

* Python does not verify semantic order: `wish(90, "Hemanth")` runs without error even if `(name, marks)` was intended.

### 2. Keyword Arguments (`kwargs`)

* Values are passed using parameter names; **order does not matter**.

* **Rules:**

  * Positional arguments **must come before** keyword arguments.

  * Cannot pass the same argument twice (`TypeError: got multiple values for argument`).

  * Passing an unknown keyword parameter raises an error *(Note: source notes write `NameError`, though Python raises `TypeError: got an unexpected keyword argument`)*.

```
def wish(name, marks):
    print(f"Congratulations {name} ({marks}%)!")

wish(name="Hemanth", marks=90)
wish(marks=90, name="Hemanth")
wish("Hemanth", marks=90)


```

### 3. Variable-Length Arguments (`*args` and `**kwargs`)

Used when the number of arguments passed at call time is unknown.

| Feature | `*args` (Variable Positional) | `**kwargs` (Variable Keyword) | 
| ----- | ----- | ----- | 
| **Collected As** | `tuple` | `dict` | 
| **Frequency** | Can be used **once** | Can be used **once** | 
| **Position** | After positional args | After **all** other arg types (last) | 
| **Packing** | In function declaration: `def f(*args):` | In function declaration: `def f(**kwargs):` | 
| **Unpacking** | In function call: `f(*collection)` | In function call: `f(**dict_name)` | 

```
def display(name, **kwargs):
    print(name, kwargs, sep='\n')

display(name="Hemanth", skill="AI")

# Unpacking a dict into keyword arguments
d = {'name': 'Hemanth', 'org': 'Tech', 'salary': '40LPA'}
def unpack(name, org, salary):
    print(name, org, salary, sep=',')

unpack(**d)


```

### 4. Default Arguments

* Parameter with a predefined default value in the function signature, used when omitted in the call and overridable when provided.

```
def fare(dist_km=0):
    print(f"Fare is {40 * dist_km} INR")

fare(2)  # Fare is 80 INR


```

### Parameter Priority / Ordering

Notes list: positional args $\rightarrow$ `*args` $\rightarrow$ default args $\rightarrow$ keyword args $\rightarrow$ `**kwargs`. *(Clarification: In standard Python function definitions, parameters with defaults precede `*args`, while keyword-only parameters follow `*args`, and `**kwargs` is always last.)*

## 4. `zip()` Function

> **Source:** `Functions and OOP -1.pdf`, Pages 11–12

* Built-in function that combines 2 or more iterables element-by-element into tuples.

* Returns a **type-castable `zip` iterator object** (used for pairing and mapping).

* **Single-use Iterator:** Once looped over or type-cast, the `zip` object is **exhausted**.

* **Dictionary Constraint:** Type-casting a `zip` object to `dict` requires **exactly 2** collections; more than 2 raises `ValueError: dictionary update sequence element #0 has length 3; 2 is required`.

```
ids = [1, 2, 3]
names = ['subaru', 'kazuma', 'denji']
shows = ['re:zero', 'konosuba', 'chainsawman']

zo = zip(ids, names)
print(list(zo))  # [(1, 'subaru'), (2, 'kazuma'), (3, 'denji')]

z1 = zip(ids, names, shows)
print(list(z1), tuple(z1))  # [(1, ...), ...] ()  <- tuple(z1) is empty (exhausted)

# Looping with unpacking
for k, v in zip(ids, names):
    print(k, v, sep=" -> ")


```

## 5. Variable Scope (Global & Local) & Nested Functions

> **Source:** `Functions and OOP -1.pdf`, Pages 13–16 | **Date:** 20 Jan 2026

### Global vs. Local Variables

* **Global Variable:** Declared outside all functions and classes (stored in global variable space on the stack, pointing to values on the heap). Accessible anywhere in the module and modifiable directly outside functions.

* **Modifying Global Inside a Function:** Requires the `global` keyword (`global a`). Attempting to modify a global variable inside a function without `global` raises `UnboundLocalError`.

* **Stack Frame Lifecycle:** Each function call creates a temporary stack frame (local variable space) that is **destroyed** once execution finishes.

### Nested Functions

* A function defined inside another function, serving as a private helper function.

* The inner function is accessible **only within the outer function** unless it is returned.

```
def outer_func():
    def inner_func():
        pass
    inner_func()

outer_func()


```

## 6. First-Class Functions, HOFs, Closures & Decorators

> **Source:** `Functions and OOP -1.pdf`, Pages 17–22 | **Dates:** 21–23 Jan 2026

### Functions as First-Class Objects

In Python, functions are first-class objects: they can be **aliased**, **passed as arguments**, and **returned** like any other value (`int`, `str`).

* **Function Aliasing:** Assigning a function's reference (without `()`) to another variable name so both point to the same function object in memory.

```
def greet():
    print("Hello")

wish = greet  # Aliasing (do NOT use parentheses)
wish()        # Invokes greet()


```

* **Higher-Order Function (HOF):** A function that takes another function as a parameter (a form of function aliasing). Stack frames are destroyed in LIFO order (inner called function first, then outer HOF).

```
def greet():
    print("Hi")

def msg(func):
    func()
    print("Have a nice day")

msg(greet)


```

### Closures

* An inner function that **remembers and accesses variables from its enclosing outer function** even **after** the outer function has finished executing.

* **Steps to Create a Closure:**

  1. Define a nested function.

  2. Define a variable local to the outer function.

  3. Access/use that enclosing variable inside the inner function.

  4. Return the inner function reference from the outer function.

* **Analogy:** Outer function = teacher; teacher leaves class $\rightarrow$ student remembers $\rightarrow$ student memory = **closure**.

```
def outer():
    var = 10
    print("outer function")
    def inner():
        print("inner function; encl. var:", var)
    return inner

return_func = outer()  # Returns inner with preserved closure var
return_func()          # Executes inner() accessing var = 10


```

### Decorators

* A wrapper function that takes another function as input, adds extra functionality before/after its execution without modifying the original function's code, and returns the enhanced wrapper.

* **Uses:** Extending functionality cleanly, code reusability, separation of concerns (logging, error handling, authentication).

```
def say_hello(func):
    def wrapper():
        print("Hello")
        func()
        print("Have a nice day")
    return wrapper

# Automatic decoration using @decorator syntax
@say_hello
def greet():
    print("Good Afternoon")

greet()
# Output:
# Hello
# Good Afternoon
# Have a nice day


```

*(Manual equivalent: `gift = wrap_gift(gift)` followed by `gift()`.)*

## 7. Lambda Functions, `map()` & `filter()`

> **Source:** `Functions and OOP -1.pdf`, Pages 23–26 | **Date:** 24 Jan 2026

### Lambda Functions

* Small, anonymous (nameless) helper function defined with the `lambda` keyword.

* **Syntax:** `lambda <parameters>: expression`

* **Rules:** No function name, no `return` keyword, **only 1 expression** allowed, result is automatically returned as a single object.

* **Uses:** One-time helper functions for HOFs; improves readability and reduces lines of code (LOC).

```
# Approach 1: Assign to a variable
add = lambda a, b: a + b
print(add(2, 8))  # 10

# Approach 2: Call directly
print((lambda a, b: a + b)(5, 5))  # 10


```

### Pre-defined Higher-Order Functions: `map()` and `filter()`

* **`map(function, iterable)`:** Applies a 1-argument function to every element in an iterable and returns a lazy `map` iterator object (**transformation**).

* **`filter(function, iterable)`:** Takes a boolean-returning function and retains only elements where the condition is `True`, returning a lazy `filter` iterator object (**conditional filtering**).

```
l = [2, 3, 4]

# map()
m1 = map(lambda x: x * 2, l)
print(list(m1))  # [4, 6, 8]

# filter()
f1 = filter(lambda x: x % 2 == 0, l)
print(list(f1))  # [2, 4]


```

## 8. Comprehensions

> **Source:** `Functions and OOP -1.pdf`, Pages 27–28 | **Date:** 27 Jan 2026

A compact, readable 1-line way to construct a new collection from an existing iterable, replacing `loop + append` patterns (often more readable than `map()` and `filter()`).

### 1. List Comprehension (`[...]`)

```
l = [10, 15, 20, 25, 30]

# Approach 1 (map-like): [expression for var in collection]
sqr_l = [ele ** 2 for ele in l]                                    # [100, 225, 400, 625, 900]

# Approach 2 (filter-like): [expr for var in collection if cond]
sqr_even_l = [ele ** 2 for ele in l if ele % 2 == 0]               # [100, 400, 900]

# Approach 3 (if-else): [true_expr if cond else false_expr for var in collection]
sqr_even_cube_odd = [ele ** 2 if ele % 2 == 0 else ele ** 3 for ele in l]
# [100, 3375, 400, 15625, 900]


```

### 2. Set Comprehension (`{...}`)

Same syntax as list comprehension using `{}` braces; **does not maintain insertion order**.

```
s = {4, 7, 23, 9, 22}
sq = {x ** 2 for x in s}
sq_even = {x ** 2 for x in s if x % 2 == 0}                                   # {16, 484}
sq_even_cube_odd = {x ** 2 if x % 2 == 0 else x ** 3 for x in s}


```

### 3. Dictionary Comprehension (`{k: v ...}`)

```
l = [1, 2, 3, 4, 5]
sq_dict = {x: x ** 2 for x in l}                                              # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
sq_even = {x: x ** 2 for x in l if x % 2 == 0}                                # {2: 4, 4: 16}
sq_even_cube_odd = {x: (x ** 2 if x % 2 == 0 else x ** 3) for x in l}         # {1: 1, 2: 4, 3: 27, 4: 16, 5: 125}


```

## 9. Iterators & Generators

> **Source:** `Functions and OOP -1.pdf`, Pages 29–33 | **Dates:** 27–28 Jan 2026

### Iterators

* An object allowing traversal through all elements of a collection **one element at a time** without needing to know its internal structure.

* `iter(iterable)`: Returns an iterator object with an internal pointer (cursor).

* `next(iterator_obj)`: Returns the next element and advances the cursor; raises **`StopIteration`** when no elements remain.

* **Examples:** `map`, `filter`, `zip`, `generator`. Internally, `for` loops use `iter()` and `next()`.

* **Iterable vs. Iterator:** An **iterable** is an infinitely reusable collection (`list`, `tuple`, `str`); an **iterator** is a **single-use** object that cannot be reused once exhausted unless recreated.

```
l = [1, 2, 3, 4, 5]
iterator_obj = iter(l)
print(next(iterator_obj))  # 1
print(next(iterator_obj))  # 2
print(list(iterator_obj))  # [3, 4, 5]
print(list(iterator_obj))  # [] (exhausted)


```

### Generators

* Any user-defined function containing at least one **`yield`** keyword becomes a **generator function**.

* Used for custom or large/infinite sequences (even numbers, Fibonacci, primes, data streams).

* Calling a generator function creates a generator object **once**. Each `next()` or loop step runs until `yield`, returns one value, and **pauses** execution state until resumed; raises `StopIteration` when exhausted.

| Feature | Generator Function (`yield`) | Regular Function (`return`) | 
| ----- | ----- | ----- | 
| **Execution** | Executes in parts (step by step) | Executes completely in one go | 
| **Values** | Yields multiple values, one per request | Returns a single final result | 
| **Memory** | Low memory usage (lazy loading) | Higher memory usage (stores everything) | 
| **Use Cases** | Streams, large datasets, sequences | Computing a single final output | 

#### Using `return` Inside a Generator

Lines below `return` are dead code. The value returned by `return` inside a generator is attached as the message/value of the `StopIteration` exception when the generator finishes.

```
def gen_ret():
    print("Part 1")
    yield 1
    print("Part 2")
    yield 2
    return "function executed, gen_obj exhausted"

gen_1 = gen_ret()
print(next(gen_1))  # 1
print(next(gen_1))  # 2
# next(gen_1)       # Raises StopIteration: function executed, gen_obj exhausted


```

## 10. Python Architecture, Packages & Dunder Variables

> **Source:** `Functions and OOP -1.pdf`, Pages 34–39 | **Dates:** 28–30 Jan 2026

### Python Execution Architecture

```
flowchart LR
    A["Source File (sample.py)"] -->|"1. Lexer / Tokenization"| B["Sequence of Tokens"]
    B -->|"2. Parser"| C["Abstract Syntax Tree (AST)"]
    C -->|"3. Compiler"| D["Bytecode (.pyc in __pycache__)"]
    D -->|"4. Module Loader"| E["Code Object (Bytecode + Metadata)"]
    E -->|"5. Python VM (PVM / CPython)"| F["Output"]


```

1. **Source File (`.py`):** Plaintext Python program.

2. **Lexing / Tokenization:** Breaks source code into tokens (identifiers, keywords, operators, literals, punctuation).

3. **Parser:** Validates grammar and builds the **Abstract Syntax Tree (AST)**.

4. **Compilation:** Converts AST into **bytecode** (`.pyc` files cached in `__pycache__` for faster loading on the same machine & Python version).

5. **Module Loading (Import System):** Loads `.py`/`.pyc` and creates **code objects** (`compiled bytecode + metadata`) in memory.

6. **PVM (Python Virtual Machine):** Execution engine (usually CPython) that runs bytecode line by line and produces output. Provides **platform independence** across Windows, Linux, macOS, Android, etc., wherever Python is installed.

### Modules, Imports & Packages

* **Module:** A single `.py` file containing variables, functions, and classes (reusable unit of code).

  * **Built-in:** `keyword`, `math`, `random`, `os`, `json`, `pickle`, etc.

  * **User-defined:** Any `.py` file we write (e.g., `sample.py`).

* **Import Keywords:**

  * `import module_name`: Loads the entire module; access members via `module_name.member_name`.

  * `import module_name as alias`: Module aliasing (e.g., `import pandas as pd`).

  * `from module_name import member_name`: Imports specific members directly (e.g., `from math import sqrt`).

* **Package:** A folder containing multiple `.py` modules plus an **`__init__.py`** file.

  * `__init__.py` marks the folder as a Python package, executes first when the package is imported, and can be empty or hold package-level initialization/configuration.

### Built-in Dunder (`__variable__`) Metadata Variables

Automatically created by Python to identify modules, track file paths, provide documentation, and control import behavior:

| Variable | Purpose | 
| ----- | ----- | 
| `__name__` | `'__main__'` when run directly; set to module filename when imported. Guard direct-only code with `if __name__ == '__main__':`. | 
| `__file__` | Absolute (full) path of the currently executing module file. | 
| `__package__` | Tells the import system which package the module belongs to. | 
| `__cached__` | Full file path of the compiled `.pyc` bytecode file for the module. | 
| `__doc__` | Stores the docstring (`"""..."""`) at the beginning of a module, class, function, or method. | 
| `__dict__` | Stores the namespace/attribute dictionary of a module, class, or object. | 

## 11. OOP Fundamentals: Classes, Objects & Memory Allocation

> **Source:** `Functions and OOP -1.pdf`, Pages 40–48 | **Date:** 31 Jan 2026

### Core OOP Structure

* **2 Core Concepts:** `Class` and `Object`.

* **4 Core Principles:** Encapsulation, Inheritance, Polymorphism, Abstraction.

* **Class:** A blueprint/logical entity/template describing **states** (variables) and **behaviors** (methods). Recommended naming: `UpperCamelCase` (`PascalCase`).

* **Object:** An instance of a class representing a real-world (`student`, `employee`, `account`) or logical (`int`, `list`, `str`) entity.

* **Instantiation:** Creating an instance via `instance_name = ClassName()`. Each instance is independent (changes to 1 instance do not affect others).

### Memory Allocation

* Defining a class creates a **class dictionary** in the heap storing class variables and methods as key-value pairs.

* Instantiating a class creates an **object dictionary** in the heap storing instance data as key-value pairs, plus a reference to its class (`apple.__class__` $\rightarrow$ `<class '__main__.Fruit'>`). `5 objects = 5 separate dicts`.

### Class Variables vs. Instance Variables

| Aspect | Class Variable | Instance Variable | 
| ----- | ----- | ----- | 
| **Definition** | Inside class body (outside methods) or via `ClassName.var = val` | Using instance reference (`instance_ref.var = val` or `self.var = val`) | 
| **Sharing** | **1 shared copy** across all instances | **Separate copy** for each instance (not shared) | 
| **Modification** | `ClassName.var = new_val` (reflects across all objects) | `instance_ref.var = new_val` (affects only that instance) | 
| **Use When** | Value is common to all instances (e.g., `school_name`, `fees`) | Value is unique per object (e.g., `name`, `marks`, `color`) | 

```
class Fruit:
    taste = 'sweet'  # Class variable

apple = Fruit()
apple.color = 'Red'    # Instance variable
apple.price = 60

banana = Fruit()
banana.color = 'Yellow'
banana.price = 20

print(apple.__class__)   # <class '__main__.Fruit'>
print(banana.__class__)  # <class '__main__.Fruit'>


```

## 12. Constructors (`__init__`) & Methods

> **Source:** `Functions and OOP -1.pdf`, Pages 49–57 | **Dates:** 2–3 Feb 2026

### Constructor / Initializer (`__init__`)

* Special dunder method automatically invoked on instantiation to initialize instance variables (an instance-type dunder method).

* `self` refers to the current instance and must be the **first parameter**. Defining `__init__` is not mandatory.

* **Two Types:**

  1. **Default Constructor:** No parameters besides `self`; initializes fixed/default values.

  2. **Parameterized Constructor:** Accepts arguments to initialize custom values per instance (for `n` parameters including `self`, pass `n - 1` arguments).

* **Advantages:** Automatic initialization, centralized/modular logic, ensures every instance receives required values.

```
class Employee:
    def __init__(self, eid, pfno, name):
        self.eid = eid
        self.pfno = pfno
        self.empname = name

emp1 = Employee(1, 12345, 'vishnu')
# Internally replaces:
# emp1 = Employee.__new__(Employee)
# Employee.__init__(emp1, 1, 12345, 'vishnu')


```

### Three Types of Methods

| Method Type | Decorator | First Param | Operates On | Called Via | 
| ----- | ----- | ----- | ----- | ----- | 
| **Class Method** | `@classmethod` | `cls` (class ref) | Accesses & modifies **class variables** | `ClassName.method()` (no instantiation needed) | 
| **Instance Method** | *(none)* | `self` (instance ref) | Accesses & modifies **instance variables** | `instance_ref.method()` | 
| **Static Method** | `@staticmethod` | *(none)* | Neither class nor instance data (utility/helper) | `ClassName.method()` | 

```
class Employee:
    company = 'ABC'
    leaves = 12

    @classmethod
    def change_struct(cls):
        print(cls.company, cls.leaves)
        cls.leaves = 16

Employee.change_struct()  # ABC 12
print(Employee.leaves)    # 16

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def change_name(self, new_name):
        self.name = new_name

    def display(self):
        print(self.name, self.marks, sep=',')

class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def square(c):
        return c ** 2

    @staticmethod
    def cube(d):
        return d ** 3

print(Calculator.add(10, 20))   # 30
print(Calculator.square(30))    # 900
print(Calculator.cube(11))      # 1331


```

* **Benefits of Methods:** Enforces validation logic before changing data, avoids code duplication (reduces LOC), adheres to OOP principles, enables abstraction.

## 13. Access Specifiers & Encapsulation

> **Source:** `Functions and OOP -1.pdf`, Pages 57–60 | **Date:** 4 Feb 2026

### Access Specifiers

Control visibility/accessibility of class members (useful only inside a class):

1. **Public:** Standard member name (no leading underscores); accessible both **inside and outside** the class.

2. **Private:** Declared with **two leading underscores** (`__membername`); **cannot** be accessed directly from outside the class, only from inside. Protects sensitive data, prevents accidental modification, and forms the foundation for encapsulation.

### Encapsulation

* **Definition:** Protecting sensitive data by making variables private and controlling access via public **getter** and **setter** methods (bundling/wrapping data and methods together).

* **Steps to Implement (Conventional Approach):**

  1. Create a public, non-abstract class with private variables (`self.__var`).

  2. Provide a public **getter** method to safely read data.

  3. Provide a public **setter** method to update data with validation.

  4. Include a non-parameterized constructor *(per class notes)*.

```
class ClassName:
    def __init__(self):
        self.__var = "initial_value"

    def set_methodname(self, new_value):
        self.__var = new_value

    def get_methodname(self):
        return self.__var


```

### Access Control Patterns & Benefits

* **Read-only data:** Provide only a getter method.

* **Write-only data:** Provide only a setter method.

* **Readable & writable data:** Provide both getter and setter methods.

* **Benefits:** Protects sensitive data from direct modification, improves readability, enables validated updates.