#!/usr/bin/env python3
"""
Topic: for loops

Theory
------
- for x in <iterable> runs the block once per item, binding x to
  each item in turn. Works on lists, strings, range(), and any
  other iterable.
- break exits the loop immediately, skipping any remaining items.
- range(stop) goes from 0 up to (not including) stop.
  range(start, stop) goes from start up to (not including) stop.
  range(start, stop, step) adds a step size — default step is 1.
  A step lets you generate multiples of a number, or filter
  even/odd values, without a modulo check.
- A for loop can have an else clause. The else block runs once the
  loop finishes normally (iterable exhausted) — but is SKIPPED if
  the loop was exited early via break. It's effectively a
  "no-break-happened" hook.
- x % n == 0 checks whether x is evenly divisible by n (remainder
  0) — the standard way to test multiples, or even/odd with n = 2.
"""

languages = ["bash", "python", "ruby"]

for lang in languages:          # iterates: "bash", then "python", then "ruby"
    print(lang)
    if lang == "python":         # stop early once "python" is hit
        break                     # "ruby" is never reached

for x in range(0, 5):            # x = 0, 1, 2, 3, 4 (5 excluded)
    print(x)

# step of 3 — every 3rd number starting at 0 (0, 3, 6, 9)
for x in range(0, 10, 3):        # x = 0, 3, 6, 9 (10 excluded)
    print(x)

# else runs because the loop completes without hitting break
for x in range(6):                # x = 0..5, no break here
    print(x)
else:
    print("Finally finished!")    # runs since the loop wasn't interrupted

# else is skipped here because break fires at x == 3
for x in range(6):
    if x == 3:
        break                      # exits before reaching else
    print(x)
else:
    print("Finally finished!")    # NOT printed — break prevented this

# multiples of 3 via modulo
for x in range(10):
    if x % 3 == 0:                 # True when x is evenly divisible by 3
        print(x)
