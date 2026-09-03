#!/usr/bin/env python3
"""
Topic: data types

Theory
------
- str: text, written in quotes. Strings are sequences, so they
  support indexing (str[i]) and slicing — indexing starts at 0,
  so "hello"[2] is the third character.
- int: whole numbers, no fixed size limit in Python (unlike Java's
  fixed-width int/long).
- float: numbers with a decimal point. Floats are stored in binary
  and can have small rounding errors (e.g. 0.1 + 0.2 != 0.3
  exactly) — worth knowing before you rely on float equality.
- bool: True or False. In Python, bool is technically a subtype of
  int (True == 1, False == 0), which is why you can sum a list of
  booleans to count how many are True.
- type(x) returns the type of x at runtime — useful for debugging
  when you're not sure what a value actually is.
"""

# string
print(type("hello"))           # <class 'str'>
print("hello"[2])               # 'l' — indexing starts at 0

# integer
print(type(5))                  # <class 'int'>

# float
print(type(5.52))               # <class 'float'>

# boolean
print(type(True))               # <class 'bool'> — True or False
