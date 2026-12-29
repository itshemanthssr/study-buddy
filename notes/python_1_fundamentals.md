---
title: "Python Fundamentals (Part 1)"
source_file: "Python-1.pdf"
date_range: "2025-11-25 to 2026-01-12"
total_pages: 55
topics:
  - Python History and Features
  - Variables, Memory Model, Identifiers, and Keywords
  - Single-Value Datatypes (int, float, bool, complex)
  - Collections (list, tuple, set, dict, str)
  - Slicing, Type Casting, and Character Conversion
  - Input, eval(), String Formatting, and print()
  - Operators (Arithmetic, Relational, Assignment, Logical, Identity, Membership, Bitwise)
  - Decision-Control Statements and Ternary Operator
  - Range, Loops (for, while, for-else, nested), and Loop Control Statements
  - Nested Collections
---

# Python Fundamentals (Part 1)

## 1. Introduction to Programming & Python Basics

> **Source:** `Python-1.pdf`, Page 1 | **Date:** Day 1 — 25 Nov 2025

### Core Definitions
- **Instruction:** The fundamental unit of a program.
- **Program:** A set of instructions.
- **Software:** A set of generic programs providing an automated solution to real-world problems (e.g., replacing postal exam results with instant, convenient email delivery).
- **Programming Language:** A language or medium used to write programs (e.g., C, C++, Java, C#, Rust, R, Python).
- **Extension:** The format in which a file is stored/exists (e.g., `python1.py`).
- **Module:** A single `.py` source file is called a module.

### Levels of Programming Languages
1. **High-Level Language:** Written in human-readable/understandable language (plain English).
2. **Intermediate-Level Language:** Neither human nor computer can directly understand it (e.g., Bytecode such as `.jar` in Java or `.pyc` in Python).
3. **Low-Level Language:** Understood only by the machine (mostly in `0`s and `1`s).

### Compilation & Platform Flow

```mermaid
flowchart LR
    A["Source File (sample.py)"] -->|"Compiler"| B["Bytecode"]
    B --> C["Windows"]
    B --> D["macOS"]
    B --> E["Linux"]
```

---

## 2. History & Definition of Python

> **Source:** `Python-1.pdf`, Page 2

### History of Python
- **Creator:** Guido van Rossum (Father of Python), Dutch (Netherlands), started in **1989**.
- **Motivation:** C and ABC already existed, so van Rossum wanted a language combining:
  - The efficiency of **C**
  - The syntax and user-friendliness of **ABC**
  - Shell-scripting-like utility on a larger scale
- **Release Timeline:**
  - **Feb 1991:** `0.9.0` (Initial official version)
  - **Jan 1994:** `1.0`
  - **Oct 2000:** `2.0`
  - **Dec 2004** *(Note: Python 3.0 was officially released in Dec 2008)*: `3.0`
- **Why the name "Python"?** Named after van Rossum's favorite British TV show, *Monty Python's Flying Circus*.

### Defining Characteristics of Python
Python is **High-Level**, **Interpreted**, **Platform-Independent**, **Object-Oriented**, and supports **Functional Programming** (functions are first-class citizens in Python: they can be stored, passed, and returned).

- **Interpreted:** Executed line by line (top-down, left-to-right).
- **Platform-Independent:** A **Platform** = Software (OS) + Hardware (Processor). Python code runs on Windows, macOS, and Linux as long as a Python interpreter is present on the machine.
- **Object-Oriented:** Utilizes classes (blueprints of variables, functions, and classes) and objects. Everything in Python is represented as objects.

```python
class Pen:
    color = "Blue"
    name = "Neon"

    def write():
        pass
```

---

## 3. Pillars of OOP, Features & Flavors of Python

> **Source:** `Python-1.pdf`, Page 3 | **Date:** Day 2 — 26 Nov 2025

### Four Pillars of OOP
1. Inheritance
2. Encapsulation
3. Polymorphism
4. Abstraction

### Features (Benefits) of Python
- **Easy to Learn:** More readable than other languages.
- **Wide Range of Libraries & Support.**
- **Dynamically Typed:** No need to specify datatypes explicitly; type checking happens at runtime.

| Java (Statically Typed) | Python (Dynamically Typed) |
| :--- | :--- |
| `int a = 10;` | `a = 15` |
| `char x = 'y';` | `x = "Hello"` |

- **Platform-Independent.**
- **Case-Sensitive.**
- **Extensible:** Allows performance-critical modules to be written in other languages like C/C++ for better efficiency.

### Flavors (Implementations) of Python
Different implementations created by different groups following Python's specification (semantics, syntax, rules):

| Flavor | Implementation Details |
| :--- | :--- |
| **CPython / Cython** | Implemented using C. Official and most popular implementation. |
| **Jython** | Implemented using Java; gains benefits like running on the JVM. |
| **IronPython** | Implemented using C# (.NET). |
| **PyPy** | Implemented using Python itself. Uses a JIT compiler; more performant, different garbage collector (GC), fewer libraries. |
| **MicroPython** | Written in C; optimized to run on microcontrollers and SBCs (e.g., ESP32, Raspberry Pi). |

---

## 4. Applications, IDLE Shell & Variables

> **Source:** `Python-1.pdf`, Page 4 | **Date:** Day 3 — 27 Oct/Nov 2025

### Applications of Python
1. **Web Applications:** Internet / URL-based apps.
2. **Desktop Applications:** Kivy, Tkinter.
3. **Mobile Apps & Games:** Pygame, Panda3D.
4. **Data Science & AI:** NumPy, Pandas, Scikit-learn, Seaborn, Matplotlib.
5. **Testing:** Selenium.

> **CLI Tip:** Run `python --version` in CMD/terminal to check the installed Python version.

### IDLE Shell
- **IDLE (Integrated Development and Learning Environment):** Default built-in code editor.
- Provides an interactive shell to run Python commands line by line, useful for immediately executing small snippets of code.

### Variables & Memory Model
- **Variable:** A named container that stores the address/value of a memory location.
- **Syntax:** `variable_name = value` (initialization; the RHS executes first).
- **Memory Layout:**
  - **Variable Space (Stack):** Stores variable name (e.g., `a`, `b`) holding the memory address reference (e.g., `111`, `222`).
  - **Value Space (Heap):** Stores the actual object/value (e.g., `10` at address `111`, `11.2` at address `222`).

```python
a = 10
b = 11.2

print(b)                # Built-in function to display output
address = id(b)         # Returns the memory address of the object as an int
print(id(b))            # Prints address in integer format
print(address)          # Prints address in integer format
print(hex(address))     # Converts address to hexadecimal (e.g., 0x7ffda9ad4ad)
```

---

## 5. Identifiers & Keywords

> **Source:** `Python-1.pdf`, Page 5 | **Date:** Day 4 — 28 Nov 2025

### Identifiers
Names given to entities in Python (variables, functions, classes, objects, modules).

**Naming Rules:**
1. **Must NOT start with a number:** `name2 = "Hemanth"` (Valid) vs `5Name = "Hemanth"` (Invalid).
2. **Must NOT contain spaces:** `firstName = "Hemanth"` (Valid) vs `first Name = "Hemanth"` (Invalid).
3. **Only ONE special character allowed (`_` underscore):** `last_Name = "Ram"` (Valid) vs `last!Name = "Ram"` (Invalid).
4. **Must NOT use keywords:** `Fi = "Hi"` (Valid) vs `if = "Hi"` (Invalid). Keywords are reserved words with predefined meaning/functionality.

### Keywords
- Python has **35 keywords**. Except for the 3 literals (`True`, `False`, `None`), all keywords are lowercase.
- **Literals:** Fixed values directly represented in code:
  - Boolean: `True`, `False` (case-sensitive)
  - `None`: Indicates the absence of a value.

```python
import keyword  # or: import keyword as k
print(keyword.kwlist)  # or: k.kwlist
```

#### Keyword Categories (Total: 35)

| Category | Keywords | Count |
| :--- | :--- | :---: |
| **Asynchronous** | `await`, `async` | 2 |
| **Control Flow** | `if`, `else`, `elif`, `for`, `while`, `break`, `continue`, `pass` | 8 |
| **Constants / Boolean** | `True`, `False`, `None` | 3 |
| **Exception Handling** | `try`, `except` *(instead of `catch`)*, `finally`, `raise`, `assert` | 5 |
| **Functions** | `def`, `return`, `yield`, `lambda` | 4 |
| **Importing** | `from`, `import`, `as` | 3 |
| **Logical / Membership / Identity** | `and`, `or`, `not`, `in`, `is` | 5 |
| **OOP / Scope** | `class`, `global`, `nonlocal`, `del` | 4 |
| **Resource Management** | `with` | 1 |

---

## 6. Identifier Naming Conventions & Datatypes Overview

> **Source:** `Python-1.pdf`, Page 6 | **Date:** Day 5 — 29 Nov 2025

### Good Practices for Naming Identifiers
1. **lowercase:** All small letters — used for variable names, function names, and module names.
2. **UPPERCASE:** All capital letters — used for constants.
3. **snake_case:** Words separated by underscores — used for multi-word variables and functions.
4. **PascalCase (UpperCamelCase):** First letter of every word capitalized — used for naming classes.

```python
# Variables (lowercase / snake_case)
age = 10
name = 'chad'
student_age = 83
employee_name = "Barry"

# Functions (lowercase / snake_case)
# print(a), id(a), hex(a), display_num(), login()

# Modules (lowercase)
# identifier.py, introduction.py, keyword.py

# Constants (UPPERCASE)
PI_VALUE = 3.14
MAX_LIMIT = 10
GRAVITY = 9.8

# Classes (PascalCase)
# BankAccount, TrainingInstitute, StudentRecord
```

### Datatype Definition
- Represents the type/nature of data stored in or assigned to a variable.
- In Python, datatypes are automatically assigned by the interpreter at runtime, making Python a **dynamically typed language**.

---

## 7. Single-Value Datatypes

> **Source:** `Python-1.pdf`, Pages 7–9 | **Dates:** Day 5–6 (1 Dec 2025)

### Classification of Datatypes
- **Single-Value Datatypes:** `int`, `float`, `bool`, `complex` *(and `str` is sometimes introduced here before collections)*.
- **Multi-Value Datatypes (Collections):** `list`, `tuple`, `dict`, `set`, `str`.

### 1. Integer (`int`)
- Whole numbers with no decimal point (positive, negative, or `0`).
- Can be of any size (no separate `long` type needed).
- `int` is also a class; calling `int()` instantiates it with its **default value `0`**.

```python
a = 59
r = type(a)
print(r)            # <class 'int'>
print(type(59))     # <class 'int'>

print(int())        # 0 (default value)
print(int(10))      # 10 (specified value)
```

### 2. Float (`float`)
- Numbers containing decimal values (precision).
- **Default value:** `0.0`.

```python
height = 5.3
print(type(height))   # <class 'float'>
print(float())        # 0.0 (default value)

nfv = float(-11.3)
print(nfv)            # -11.3 (custom value)
```

### 3. Boolean (`bool`)
- Represents truth values: `True` or `False`.
- Subtype of `int` (`True` = `1`, `False` = `0`).
- **Default value:** `False`.

```python
is_married = False
is_indian = True
is_adult = True

print(type(is_married))  # <class 'bool'>
print(bool())            # False (default value)
```

### 4. Complex (`complex`)
- Real + imaginary number where the imaginary part is suffixed with `j` or `J`.
- **Syntax:** `p + qj` or `p - qj` (`p + jq` is invalid; `jj`, `Jj`, `jJ`, `JJ` are invalid).
- **Default value:** `0j`.
- Used in scientific computing and mathematical notations.
- The only way to verify a complex literal is the presence of the imaginary part (`j`/`J`).

```python
c = 5 - 3j  # Also valid: -5 + 3j, 5 + 3j, -5 - 3j, 3j, -3j
print(type(c))     # <class 'complex'>
print(complex())   # 0j (default value)
```

---

## 8. Collections Overview

> **Source:** `Python-1.pdf`, Page 9 | **Date:** Day 7 — 2 Dec 2025

A **Collection** (multi-valued datatype) is a data structure that stores multiple elements/values.

| Mutability | Collection Types |
| :--- | :--- |
| **Mutable** (modifiable) | `list`, `set`, `dict` |
| **Immutable** (unchangeable) | `tuple`, `str` |

### Bracket Terminology
- `()`: Parenthesis / Parentheses
- `[]`: Bracket / Brackets
- `{}`: Brace / Braces

---

## 9. List

> **Source:** `Python-1.pdf`, Pages 10–14 | **Dates:** Day 7–10 (2–5 Dec 2025)

### Creation & `len()`
- Empty list: `empty_list = []` or `list()`.
- Filled list: `[v1, v2, v3, ..., vn]`.
- `len(<collection>)`: Only accepts a collection as input; returns the number of elements in it.

```python
empty_list = []
dt = type(empty_list)
print(dt)                  # <class 'list'>
print(empty_list)          # []
elements = len(empty_list)
print(elements)            # 0
```

### Features of List
1. **Index-based:** Assigns a unique position number to every element.
   - **Positive indexing (left to right):** `0` (first) to `n - 1` (last).
   - **Negative indexing (right to left):** `-1` (last) to `-n` (first).
2. **Maintains insertion order:** Preserves the order in which elements are added.
3. **Supports homogeneous and heterogeneous elements:** Same or different datatypes in one list.
4. **Allows duplicate elements.**
5. **Mutable:** Elements can be modified in place (updating an index updates its reference in the heap).

```python
l = [10, 20, 30, 40]
# Positive indices:  0   1   2   3
# Negative indices: -4  -3  -2  -1

print(l)       # [10, 20, 30, 40]
print(l[0])    # 10
print(l[-4])   # 10

l_het = [10, 20, 30, 4 + 12j, True]  # Heterogeneous
l_dup = [10, 20, 30, 10]             # Duplicates allowed
l_dup[1] = 250                       # Mutation
print(l_dup)                         # [10, 250, 30, 10]
```

### Function vs Method
- **Function:** A named block of code that performs an operation or task when called/invoked.
- **Method:** A function written/defined within a class (called via an instance reference, e.g., `l.append()`, because `append` does not exist outside a `list`).

### List Methods

| # | Method | Description |
| :---: | :--- | :--- |
| 1 | `append(element)` | Adds element to the end of the list. |
| 2 | `insert(index, element)` | Inserts element at `index`; shifts existing elements from that index right by 1. |
| 3 | `count(object)` | Returns number of occurrences of `object` (`0` if absent). |
| 4 | `index(object, start, end)` | Returns index of first occurrence (`start` defaults to `0`, `end` defaults to `n-1`/end of list; `start` and `end` are optional). |
| 5 | `pop([index])` | Removes and returns the last element (or element at specified `index`). |
| 6 | `remove(object)` | Removes the **first occurrence** of `object` from the list. |
| 7 | `clear()` | Removes all elements from the list. |
| 8 | `reverse()` | Reverses the order of elements in place (returns `None`). |
| 9 | `sort(reverse=False)` | Sorts elements in ascending order in place (`reverse=True` for descending). |
| 10 | `extend(iterable)` | Adds all elements of an iterable (e.g., list, tuple) into the list. |

```python
# index() examples
l = [10, 15, 20, 25, 30, 10, 35, 10, 40, 45, 10]
print(l.index(10))        # 0
print(l.index(10, 1))     # 5
print(l.index(10, 6))     # 7
print(l.index(10, 6, 9))  # 7
print(l.index(10, -1))    # 10

# Combined list operations
l = [10, 20, 30, 40, 10]
l.remove(10)          # [20, 30, 40, 10] (removes index 0 first)
l2 = [15, 25]
l.extend(l2)          # [20, 30, 40, 10, 15, 25]
l.reverse()           # [25, 15, 10, 40, 30, 20] (returns None)
ler = l.pop(3)        # 40
lpop = l.pop()        # 20
print(l)              # [25, 15, 10, 30]
l.sort()              # [10, 15, 25, 30]
l.clear()             # []
print(l)              # []
```

---

## 10. Tuple

> **Source:** `Python-1.pdf`, Pages 14–15 | **Date:** Day 10

### Creation & Features
- Empty tuple: `empty_tuple = ()` or `tuple()`.
- Filled tuple: `filled_tuple = (10, 20, 11.1, 3.4)`.
- **Features:** Index-based, maintains insertion order, allows homogeneous & heterogeneous data, allows duplicates, and is **IMMUTABLE**.
- **Real-world uses:** Coordinates `(latitude, longitude)`, calendar months, RGB color values `(255, 0, 0)`.

### Tuple Methods
Because tuples are immutable, mutating list methods (`append`, `insert`, `pop`, `remove`, `clear`, `reverse`, `sort`, `extend`) are **not available**. Only 2 methods exist:
1. `count(element)`: Returns the number of occurrences of `element`.
2. `index(object)`: Returns the index position of the first occurrence of `object`.

---

## 11. Set

> **Source:** `Python-1.pdf`, Pages 15–17 | **Dates:** Day 11–12 (16–17 Dec 2025)

### Creation & Features
- Empty set: `empty_set = set()` *(Note: `{}` creates an empty `dict`, not a `set`)*.
- Filled set: `s1 = {10, 1.1, True, 49, 5 + 4j}`.
- **Features:**
  - **NOT index-based** (`s1[0]` raises `TypeError`).
  - **Does NOT maintain insertion order** (may print in any order).
  - Supports homogeneous & heterogeneous hashable objects.
  - **Does NOT allow duplicates.**
  - **MUTABLE.**

### Set Methods

| # | Method | Description |
| :---: | :--- | :--- |
| 1 | `add(object)` | Adds an element arbitrarily without maintaining order. |
| 2 | `pop()` | Removes and returns an arbitrary element from the set. |
| 3 | `remove(object)` | Removes the specified element; raises `KeyError` if not found. |
| 4 | `discard(object)` | Same as `remove()`, but does **not** raise `KeyError` if absent. |
| 5 | `update(set_ref)` | Updates the set in place with the union of itself and another set. |
| 6 | `issubset(set_ref)` | Returns `True` if every element of this set is present in `set_ref`. |
| 7 | `issuperset(set_ref)` | Returns `True` if this set contains all elements of `set_ref`. |
| 8 | `union(set_ref)` | Returns a **new set** containing the union ($s_1 \cup s_2$). |
| 9 | `intersection(set_ref)` | Returns a **new set** containing common elements ($s_1 \cap s_2$). |
| 10 | `difference(set_ref)` | Returns a **new set** with elements in this set but not in `set_ref` ($s_1 - s_2$). |
| 11 | `isdisjoint(set_ref)` | Returns `True` if two sets have no common elements ($s_1 \cap s_2 = \emptyset$). |
| 12 | `symmetric_difference(iterable)` | Returns a **new set** with uncommon elements from both sets. |
| 13 | `clear()` | Removes all elements from the set (leaves `set()`). |

```python
a1 = {10, 20, 30}
a2 = {10, 20, 30, 40}
print(a1.issubset(a2))    # True
print(a2.issuperset(a1))  # True

s1 = {10, 20}
s2 = {10, 20, 30}
print(s2.difference(s1))  # {30}
print(s1.difference(s2))  # set()
print(s1.isdisjoint(s2))  # False

s1 = {10, 20}
s2 = {20, 30, 40}
s3 = s1.symmetric_difference(s2)  # {10, 30, 40}
s3.clear()                        # set()
```

---

## 12. Dictionary (`dict`)

> **Source:** `Python-1.pdf`, Pages 18–20 | **Dates:** Day 12–13 (17–18 Dec 2025)

### Creation & Features
- Collection of **key-value pairs** (`item`).
- Empty dict: `empty_di = {}` or `dict()`.
- Filled dict: `{key1: value1, key2: value2, ..., keyn: valuen}`.
- **Features:**
  - **Key-based** (NOT index-based).
  - Maintains insertion order.
  - Keys and values can be heterogeneous.
  - **Keys cannot be duplicated** and **must be immutable**; values can be duplicated.
  - **Mutable.**
  - Accessing a non-existent key via subscript (`fd[key]`) raises a `KeyError`.

```python
fd = {1: 100, 2.2: 200, 3: 33.4, 4: 200}
print(type(fd))   # <class 'dict'>
print(fd[3])      # 33.4
fd[3] = 33        # Update existing key
fd[5] = 0         # Add new item using subscript notation
```

### Dictionary Methods

| # | Method | Description |
| :---: | :--- | :--- |
| 1 | `get(key)` | Returns the value corresponding to `key` (returns `None` if absent). |
| 2 | `setdefault(key, value)` | Adds a new key-value pair to the dict if `key` does not exist. |
| 3 | `pop(key)` | Removes the item with `key` and returns its value. |
| 4 | `keys()` | Returns a dynamic, read-only **view object** displaying all keys (`dict_keys([...])`). Updates automatically as the dict changes without copying it. |
| 5 | `values()` | Returns a view object displaying all values (`dict_values([...])`). |
| 6 | `items()` | Returns a view object displaying all `(key, value)` pairs (`dict_items([...])`). |
| 7 | `clear()` | Removes all items from the dict (leaves `{}`). |
| 8 | `update(other_dict)` | Adds/updates items from one dict into another dict. |

```python
fd = {1: 100, 2: 200}
keys_view = fd.keys()
print(keys_view)     # dict_keys([1, 2])
print(fd.values())   # dict_values([100, 200])
print(fd.items())    # dict_items([(1, 100), (2, 200)])
fd.clear()
print(fd)            # {}
```

---

## 13. Strings (`str`)

> **Source:** `Python-1.pdf`, Pages 20–23 | **Dates:** Day 13–15 (18–20 Dec 2025)

### Definition & Features
- A collection of characters enclosed in quotes (`'...'`, `"..."`, or `'''...'''`), including uppercase/lowercase alphabets, numbers, and special characters.
- **Features:** Index-based, maintains insertion order, and is **IMMUTABLE**.
- Because strings are immutable, **all string methods return a new string** without modifying the original.

```python
name = 'Hemanth'
filename = "Hemanth's File"
doc_str = '''Hemanth said "Enjoy your work!" so he will follow his own advice'''
```

### String Methods

| # | Method | Description |
| :---: | :--- | :--- |
| 1 | `capitalize()` | Uppercases the first character of the string. |
| 2 | `title()` | Uppercases the first letter of each word (title case). |
| 3 | `upper()` | Converts all letters to uppercase. |
| 4 | `isupper()` | Returns `True` if all cased characters are uppercase. |
| 5 | `lower()` | Converts all letters to lowercase. |
| 6 | `islower()` | Returns `True` if all cased characters are lowercase. |
| 7 | `swapcase()` | Swaps lowercase characters to uppercase and vice versa. |
| 8 | `startswith(substr)` | Returns `True` if string starts with `substr`. |
| 9 | `endswith(substr)` | Returns `True` if string ends with `substr`. |
| 10 | `count(substr)` | Returns number of occurrences of `substr`. |
| 11 | `index(substr)` | Returns index of first occurrence of `substr`. |
| 12 | `isalpha()` | Returns `True` if string has alphabets only (excludes spaces). |
| 13 | `isdecimal()` | Returns `True` if string has digits only (excludes spaces). |
| 14 | `isalnum()` | Returns `True` if alphanumeric, alphabets-only, or digits-only (excludes spaces/special chars). |
| 15 | `replace('substr', 'new_str')` | Returns a new string replacing occurrences of `substr` with `new_str`. |
| 16 | `lstrip()` | Removes leading whitespace (left side). |
| 17 | `rstrip()` | Removes trailing whitespace (right side). |
| 18 | `strip()` | Removes both leading and trailing whitespace. |
| 19 | `split()` | Returns a `list` of substrings split from the string (e.g., `len(s.split())` counts words). |

---

## 14. Slicing

> **Source:** `Python-1.pdf`, Pages 23–24 | **Date:** Day 15 — 22 Dec 2025

### Concept
- **Indexing** extracts 1 element; **Slicing** extracts a chunk/portion (`n` elements) from a sequence datatype, returning the same datatype (analogy: slice a pizza, get a pizza slice).
- Works **only** with index-based ordered sequences: `list`, `tuple`, `str`.
- **Syntax:** `sequence_ref[start_index : end_index : step]`
  - `start_index`: **Inclusive** (default: `0`).
  - `end_index`: **Exclusive** — stops at `end_index - 1` (default: `len(sequence)`).
  - `step`: Increment/decrement (default: `1`).

```python
l = [10, 20, 30, 40, 50, 60, 70, 80]
# +ve:  0   1   2   3   4   5   6   7
# -ve: -8  -7  -6  -5  -4  -3  -2  -1

print(l[1:5:1])      # [20, 30, 40, 50]
print(l[0:7:2])      # [10, 30, 50, 70]
print(l[::2])        # [10, 30, 50, 70]
print(l[::])         # [10, 20, 30, 40, 50, 60, 70, 80]
print(l[::-1])       # [80, 70, 60, 50, 40, 30, 20, 10]
print(l[6:3:-1])     # [70, 60, 50]
print(l[-2:-5:-1])   # [70, 60, 50]

s = 'dog'
print(s[::-1])       # 'god'

t = (10, 20, 30, 40, 50, 60, 70, 80)
print(t[6:3:-1])     # (70, 60, 50)

s1 = '12345678'
print(s1[6:3:-1])    # '765'
```

---

## 15. Type Casting & Character Conversion

> **Source:** `Python-1.pdf`, Pages 24–28 | **Dates:** Day 15–17 (22–24 Dec 2025)

### Type Casting Overview
The process of converting a value's datatype into another.
- **Why?**
  1. To format data as required.
  2. To match datatypes for suitable operations.
  3. To store data in a different datatype.
- **Two Types:**
  - **Implicit:** Automatic, performed by Python during operations.
  - **Explicit:** Manual, performed by the programmer using class constructors (`int()`, `float()`, `list()`, etc.).

### Implicit Type Casting (Single-Value)
Hierarchy: `bool` $\rightarrow$ `int` $\rightarrow$ `float` $\rightarrow$ `complex`

```python
print(True + 4)                     # 5
print(True + 7.4)                   # 8.4
print(True + 3 + 8j)                # 4 + 8j
print(5 + 4j + True + 3 + 7.5)      # 16.5 + 4j
print(12 + 3.14)                    # 15.14
print(12 + 7 - 3.1j)                # 19 - 3.1j
print(6.1 - 2 - 1j)                 # 4.1 - 1j
```

### Explicit Type Casting (Single-Value)
- Converting **smaller to bigger** or **bigger to smaller** via class names.
- **Important Restriction:** Converting `complex` to `int` or `float` raises a `TypeError`.

```python
b, i, f, c = True, 23, 4.7, 3.2j

# Smaller to bigger
b_i = int(b)       # 1
b_f = float(b)     # 1.0
b_c = complex(b)   # (1+0j)
i_f = float(i)     # 23.0
i_c = complex(i)   # (23+0j)
f_c = complex(f)   # (4.7+0j)

# Bigger to smaller
i_b = bool(i)      # True (bool(0) -> False)
f_b = bool(f)      # True
c_b = bool(c)      # True
f_i = int(f)       # 4
# int(c)           # Raises TypeError
# float(c)         # Raises TypeError
```

### Explicit Type Casting (Multi-Valued Datatypes)
Multi-valued datatypes support **only explicit** type casting via `class_name()`:
- `list` $\rightarrow$ `tuple`, `set`, `str`
- `tuple` $\rightarrow$ `list`, `set`, `str`
- `set` $\rightarrow$ `list`, `tuple`, `str`
- `str` $\rightarrow$ `list`, `tuple`, `set` (splits into individual characters; `set()` removes duplicates)
- `dict` $\rightarrow$ `list` (keys only), `tuple` (keys only), `set` (keys only), `str` (full string of items, i.e., both keys and values)

```python
l = [10, 20, 30, 40]
print(tuple(l), set(l), str(l))

st = "python"
print(list(st))       # ['p', 'y', 't', 'h', 'o', 'n']
print(tuple(st))      # ('p', 'y', 't', 'h', 'o', 'n')
print(set("Hello"))   # {'H', 'e', 'l', 'o'} (unordered, duplicates removed)

d = {1: 100, 2: 200, 3: 300}
print(list(d))        # [1, 2, 3]
print(tuple(d))       # (1, 2, 3)
print(set(d))         # {1, 2, 3}
print(str(d))         # "{1: 100, 2: 200, 3: 300}"
```

### Character Conversion (Unicode Code Points)
- Python represents every character by a unique numeric value called its **Unicode Code Point (UCP)** (including ASCII values).
- `chr(numeric_value)`: Returns the character for a given UCP.
- `ord('char')`: Returns the UCP of a single character (`str` of length 1).

```python
print(chr(65))    # 'A'
print(chr(90))    # 'Z'
print(chr(97))    # 'a'
print(chr(122))   # 'z'
print(chr(32))    # ' ' (whitespace)

print(ord('A'))   # 65
print(ord('z'))   # 122
print(ord(' '))   # 32
```

---

## 16. Input, `eval()`, String Formatting & `print()`

> **Source:** `Python-1.pdf`, Pages 28–35 | **Dates:** Day 17–20 (24–29 Dec 2025)

### `input()` Function
- Built-in function to take and return user input from the keyboard **always in `str` form**.
- **Syntax:** `var_name = input('message displayed on console')`

```python
usr_in = input('Enter int value: ')
print(usr_in, type(usr_in))  # e.g., 4 <class 'str'>

# Type-casting input
n1 = int(input('1: '))       # e.g., 10
n2 = float(input('2: '))     # e.g., 2.5
print(n1 + n2, type(n1 + n2))  # 12.5 <class 'float'>
```

### `eval()` Function
- Built-in function that evaluates a string as a Python **expression** (a combination of values, operators, and functions resulting in a single value) and returns the result.
- Performs implicit type-casting automatically and recognizes both single-valued and multi-valued datatypes.

```python
u1 = eval(input("Enter a valid expression: "))  # e.g., (6+5)//2.5 -> 4.0 <class 'float'>

print(type(eval('3.14')))         # <class 'float'>
print(type(eval('[10, 20, 30]'))) # <class 'list'>
print(type(eval('3+5j')))         # <class 'complex'>
print(type(eval('{}')))           # <class 'dict'>
print(type(eval('set()')))        # <class 'set'>

a, b, c = 2, 3, 4
res = eval('a + b * c')           # 14 <class 'int'>
res2 = eval("len('python') + 4")  # 10 <class 'int'>
```

### String Concatenation & Formatting
- **Concatenation:** Joining 2 or more strings using `+`.
- **String Formatting (3 ways):**
  1. **f-string** (`f"..."`) — implicitly type-casts variables, most readable, supports expressions inside `{}`.
  2. `format()` method.
  3. C-style (old) `%` formatting (`%d`, `%s`, etc.).

```python
f_name = "Fujimaru"
l_name = "Ritsuka"
print(f_name + l_name)  # FujimaruRitsuka

name = "Kamado Tanjiro"
age = 22
job = "Demon Slayer"
desc = f"I am {name}, {age} years old. I am a {job}."
print(desc)  # I am Kamado Tanjiro, 22 years old. I am a Demon Slayer.
```

### `print()` Function
- Built-in function to display output on the console; automatically type-casts arguments to `str` if needed.
- Has **2 default keyword arguments**:
  1. `sep=' '` (default separator/delimiter is a single space; for `n` values, `n - 1` separators are used).
  2. `end='\n'` (displayed after all values; default newline puts successive `print()` calls on separate lines).

```python
print(29, 12, 2025)            # 29 12 2025
print(29, 12, 2025, sep='-')   # 29-12-2025
print(29, 12, 2025, sep='/')   # 29/12/2025

print("Hello", end=' ')
print("World")                 # Output line 1: Hello World
print("Python")                # Output line 2: Python

print(1, 2, 3, 4, 5, sep='*', end='!')
print("Hi")                    # Output: 1*2*3*4*5!Hi
```

---

## 17. Operators in Python

> **Source:** `Python-1.pdf`, Pages 35–41 | **Dates:** Day 21–23 (31 Dec 2025 – 2 Jan 2026)

An **Operator** is a special symbol that performs an operation. Python has **7 types of operators**.

### 1. Arithmetic Operators
For `a = 10`, `b = 5`:

| Operator | Name | Example | Result | Notes |
| :---: | :--- | :--- | :---: | :--- |
| `+` | Addition | `a + b` | `15` | |
| `-` | Subtraction | `a - b` | `5` | |
| `*` | Multiplication | `a * b` | `50` | Also works between `str` and `int`: `10 * "Hi"` repeats `"Hi"` 10 times. |
| `/` | Division | `a / b` | `2.0` | Always returns quotient with decimal (`float`). |
| `//` | Floor Division | `a // b` | `2` | Closest quotient without decimal. |
| `%` | Modulus | `a % b` | `0` | Remainder. |
| `**` | Exponentiation | `a ** b` | `100000` | Base raised to power. |

```python
base_num = int(input("Enter a base number: "))
power_num = int(input("Enter a power number: "))
exp_num = base_num ** power_num
print(f"{base_num} raised to {power_num} is {exp_num}.")
```

### 2. Relational (Comparison) Operators
Always return a **boolean** (`True` or `False`). For `a = 10`, `b = 5`:
- `a > b` (`True`), `a >= b` (`True`), `a < b` (`False`), `a <= b` (`False`), `a == b` (`False`), `a != b` (`True`).

### 3. Assignment Operators
Assign values to variables, optionally combined with an operation:
- `=` (simple assignment)
- `+=` (add & assign, e.g., `c = 30; c += 5` $\rightarrow$ `35`)
- `-=` (subtract & assign), `*=` (multiply & assign), `/=` (divide & assign), `//=` (floor divide & assign), `%=` (modulus & assign), `**=` (exponentiate & assign).

### 4. Logical Operators
Combine conditional statements; return boolean values:
- **`and` (AND gate):** Returns `True` only when **both** operands are `True`.
- **`or` (OR gate):** Returns `True` if **at least one** operand is `True`.
- **`not` (NOT gate):** Inverts the boolean value (negation).

### 5. Identity Operators
Compare memory locations/addresses (`id()`):
- **`is`:** `True` if both variables point to the same memory location.
- **`is not`:** `True` if they do NOT point to the same memory location.

```python
i1 = 10
i2 = 10
i3 = 20
print(i1 is i2)      # True
print(i1 is i3)      # False
print(i1 is not i3)  # True
```

### 6. Membership Operators
Check whether a value is part of a sequence/collection (`list`, `tuple`, `str`, `set`, `dict`):
- **`in`:** `True` if value is present.
- **`not in`:** `True` if value is absent.

### 7. Bitwise Operators
Operate on binary representations (bits). Binary literals in Python use the `0b` prefix (e.g., `0b1100`), and `bin(x)` converts an integer to its binary string representation.

For `a = 12` (`00001100`) and `b = 5` (`00000101`):

| Operator | Name | Rule / Shortcut | Example | Binary Result | Decimal |
| :---: | :--- | :--- | :--- | :--- | :---: |
| `&` | Bitwise AND | `1` if both bits are `1` | `a & b` | `00000100` | `4` |
| `\|` | Bitwise OR | `1` if at least one bit is `1` | `a \| b` | `00001101` | `13` |
| `^` | Bitwise XOR | `1` if both bits are different | `a ^ b` | `00001001` | `9` |
| `~` | Bitwise NOT | Inverts bits; shortcut: `-(a + 1)` | `~a` | `11110011` (2's comp) | `-13` |
| `<<` | Left Shift | Shifts bits left, pads right with `0`; shortcut: `val * 2^n` | `a << 2` | `00110000` | `48` |
| `>>` | Right Shift | Shifts bits right, pads left with `0`; shortcut: `val // 2^n` | `a >> 2` | `00000011` | `3` |

---

## 18. Decision-Control Statements

> **Source:** `Python-1.pdf`, Pages 42–46 | **Dates:** Day 23–25 (2–5 Jan 2026)

### Indentation
- Leading spaces at the beginning of a line define a block of code in Python (`if`, `else`, loops, etc.).
- Failing to follow proper indentation raises an `IndentationError`.

### 1. `if` Statement
Executes a block of code if the condition is `True`. Multiple independent `if` statements are all checked (ideal for independent/mutually exclusive checks).

```python
n = int(input("Enter a number: "))
if n > 0:
    print(f"{n} is positive")
print("End")
```

### 2. `if-else` Statement
Used for 2 mutually exclusive possibilities. `else` acts as a fallback when `if` is `False` and **never has a condition**.

```python
age = int(input("Enter age: "))
if age >= 18:
    print(f"Person aged {age} is an adult.")
else:
    print(f"Person aged {age} is a minor.")
```

### 3. `if-elif-else` Ladder
Tests multiple conditions in order; executes the block of the **first matching condition**. Can have any number of `elif` blocks and at most one optional `else` block at the end.

```mermaid
flowchart TD
    S(["Start"]) --> C1{"if condition1"}
    C1 -->|"True"| B1["if block"]
    C1 -->|"False"| C2{"elif condition2"}
    C2 -->|"True"| B2["elif block 1"]
    C2 -->|"False"| CN{"elif condition n"}
    CN -->|"True"| BN["elif block n"]
    CN -->|"False"| E["else block"]
    B1 --> End(["End"])
    B2 --> End
    BN --> End
    E --> End
```

### 4. Nested `if` / `if-else`
Placing one `if` (or `if-else`) block inside another to test a condition inside another condition.

```python
if condition1:
    if condition2:
        # inner if-block
        pass
    else:
        # inner else-block
        pass
```

### 5. Conditional Expression (Ternary Operator)
- **Syntax:** `var_name = <true_expression> if <condition> else <false_expression>`

```python
age = int(input("Enter age: "))
result = "Adult" if age >= 18 else "Minor"

num = int(input("Enter an integer: "))
res2 = "Positive" if num >= 0 else "Negative"
res3 = num * 2 if num >= 0 else num / 2

string1 = input("Enter a string: ")
print(string1.upper() if len(string1) > 5 else string1.lower())
```

---

## 19. `range` & Looping Statements

> **Source:** `Python-1.pdf`, Pages 46–53 | **Dates:** Day 26–30 (6–10 Jan 2026)

### `range` Class
Instantiating `range()` creates a sequence of numbers for counting, indexing, and iteration.
- **Syntax:**
  1. `range(stop)` (default `start = 0`, `step = 1`)
  2. `range(start, stop)`
  3. `range(start, stop, step)`
- **Bounds:** `start` is **inclusive**, `stop` is **exclusive**.
- **Features:** Immutable, **memory-efficient** (generates numbers dynamically on demand instead of storing all `n` numbers in memory like a list), supports indexing/slicing, iterable.

```python
r1 = range(5)             # range(0, 5) -> 0, 1, 2, 3, 4
r2 = range(5, 11)         # range(5, 11) -> [5, 6, 7, 8, 9, 10]
r3 = range(15, 25, 2)     # [15, 17, 19, 21, 23]
print(list(r2))           # [5, 6, 7, 8, 9, 10]
```

### Looping Statements Overview
Execute a block of code repeatedly until a condition is satisfied; avoids repetition and automates tasks over collections.
1. **`for` loop:** Fixed/known number of iterations; works with `range` and collections (`list`, `tuple`, `set`, `dict`, `str`).
2. **`while` loop:** Used when the number of iterations is unknown; runs until the condition becomes `False`.
3. **Nested `for` loop:** A `for` loop inside another `for` loop.

### `for` Loop

```python
l = [10, 20, 30]
for element in l:
    print("Hello")  # Prints "Hello" 3 times

for i in range(4, 13, 4):
    print(i)        # 4, 8, 12

for i in (10, 20, 30, 40):
    print(i, end=" ")  # 10 20 30 40
```

### `while` Loop
Requires three components: **1) initialization variable**, **2) condition**, and **3) updation logic**.
> **Warning:** Omitting updation logic in a `while` loop causes an **infinite loop**.

```python
var = 1
while var < 6:
    print("Hello")
    var += 1
```

### Loop Control Statements
1. **`break`:** Prematurely terminates and exits the loop. Any lines below `break` inside the loop do not run; lines outside the loop execute normally afterward. Avoids redundant iterations.
2. **`continue`:** Skips the rest of the current iteration and moves to the next iteration without stopping the loop.
3. **`pass`:** Does nothing; acts as a syntactic placeholder since indented code blocks cannot be left empty.

```python
# break example
for i in [1, 3, 5, 7]:
    if i > 5:
        break
    print(i)          # 1, 3, 5
print("outside loop")

# continue example
for i in range(1, 11):
    if i == 3 or i == 7:
        continue
    print(i)          # Prints 1..10 skipping 3 and 7

for c in "hello yellow":
    if c == 'l':
        continue
    print(c, end='')  # heo yeow

# pass example
for i in range(1, 10):
    pass
```

### `for-else` Construct
The `else` block executes **only when the loop finishes normally** without encountering a `break` statement.

```mermaid
flowchart TD
    A{"Loop test expression"} -->|"Loop completed"| E["else block"]
    A -->|"True"| B{"break condition"}
    B -->|"True"| BR["break"]
    B -->|"False"| R["Remaining for-loop body"]
    R --> A
    BR --> End(["Stop / End"])
    E --> End
```

### Nested `for` Loop

```python
for i in range(5, 6, 1):
    for j in range(1, 11, 1):
        print(f"{i} * {j} = {i * j}")
```

---

## 20. Nested Collections

> **Source:** `Python-1.pdf`, Pages 54–55 | **Date:** Day 31 — 12 Jan 2026

A **Nested Collection** is a collection containing another collection:
- List of Lists (Nested List)
- Dictionary of Dictionaries (Nested Dict)
- List of Dictionaries
- Dictionary of Lists

### 1. Nested List

```python
l = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]
print(l[0])     # [10, 20, 30]
print(l[0][1])  # 20
```

### 2. Nested Dictionary

```python
nd = {1: {'A': 10, 'B': 5}, 2: {'C': 20, 'D': 10}}

box = {
    'pen': {'name': 'Reynolds', 'cost': 25},
    'eraser': {'name': 'Nataraj', 'cost': 5},
    'scale': {'name': 'Doms', 'cost': 20},
}

# Accessing nested values via subscript
for item in box:
    if box[item]['cost'] > 10:
        print(item, '->', box[item]['name'])

# Accessing nested values safely via .get()
for item in box:
    details = box.get(item)
    if details.get('cost') > 10:
        print(item, '->', details.get('name'))
```
