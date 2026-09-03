#!/usr/bin/env python3
"""
Topic: functions

Theory
------
- A function is defined with def, a name, parentheses, and a colon.
  The indented block below it is the function body.
- Naming rules: must start with a letter or underscore, can only
  contain letters/numbers/underscores after that, and names are
  case-sensitive (my_function and My_Function are different names).
- A function isn't executed when defined — only when called, i.e.
  my_function() with parentheses.
- Parameters let you pass data in; return sends a result back to
  the caller and immediately stops the function (any code after
  return in that call never runs).
- A function with no return statement returns None implicitly.
- pass is a no-op placeholder — used when a function needs to
  exist (e.g. to keep code runnable) before its body is written.
"""

def my_function():             # defines the function — nothing runs yet
    print("Hello from a function")

my_function()                   # this call is what actually executes the body


def fahrenheit_to_celsius(fahrenheit):   # 'fahrenheit' is a parameter, filled in on each call
    return (fahrenheit - 32) * 5 / 9      # return ends the function and sends this value back

print(fahrenheit_to_celsius(77))    # call 1 — argument 77 becomes 'fahrenheit' inside the function
print(fahrenheit_to_celsius(95))    # call 2 — same function, different argument
print(fahrenheit_to_celsius(50))    # call 3 — function is reused, not redefined


def get_greeting():
    return "Hello from a function"   # returns a string instead of printing it directly

print(get_greeting())                 # print() here does the actual printing, not the function


def placeholder_function():
    pass  # structure defined, implementation to follow — calling this does nothing and returns None


