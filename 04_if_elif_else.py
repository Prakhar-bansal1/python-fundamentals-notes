#!/usr/bin/env python3
"""
Topic: if / elif / else

Theory
------
- Python evaluates if/elif/else top to bottom and runs the first
  branch whose condition is True; if none match, else runs (else
  is optional).
- There's no switch/case in core Python (pre-3.10) — chained
  elif is the idiomatic equivalent for multiple branches.
- Indentation is not a style choice here — it's how Python defines
  a block. Mixing tabs and spaces, or inconsistent indent width,
  raises an IndentationError. Pick one (spaces, 4-space width is
  the PEP 8 standard) and stay consistent.
- input() always returns a str. Comparing strings with > is
  lexicographic (dictionary-order) comparison, not numeric —
  "9" > "10" evaluates True, because "9" sorts after "1"
  character by character. Cast to int (or float) before doing
  numeric comparisons.
"""

fnum = int(input("First number: "))
snum = int(input("Second number: "))

if fnum > snum:
    print("First number is larger")
elif snum > fnum:
    print("Second number is larger")
else:
    print("Both numbers are the same")
