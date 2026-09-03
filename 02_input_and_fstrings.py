#!/usr/bin/env python3
"""
Topic: input() and string formatting

Theory
------
- input(prompt) pauses execution, shows the prompt, and returns
  whatever the user types as a str — always a str, even if they
  type a number. That's the source of the bug fixed in
  04_if_elif_else.py.
- String concatenation with + only works between strings; mixing
  a str and a non-str (e.g. "Age: " + 25) raises a TypeError.
- f-strings (f"...{expr}...") evaluate any expression inside {}
  and insert it directly into the string. They're the modern,
  preferred way to format strings in Python 3.6+ — more readable
  and less error-prone than + concatenation, especially once
  you're combining more than two or three values.
"""

# Basic input — store then use
ip = input("What's the target IP? ")
print("You are targeting " + ip)
# Example run:
# What's the target IP? 10.10.10.10
# You are targeting 10.10.10.10

# Two inputs, combined two ways
fname = input("First name: ")
lname = input("Last name: ")

print(f"Your name is {fname} {lname}")       # f-string (preferred)
print("Your name is " + fname + " " + lname)  # string concatenation
