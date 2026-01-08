#  File: division.py
#  Copyright (c) 2025 Robert L. Ross
#  All rights reserved.
#  Open-source license to come.
#  Created by: Robert L. Ross
#
import math

print("7 / 2 = ", 7 / 2)  # python division always returns floating point values
print("5 / 1 = ",  5 / 1 )
print("5.0 / 1.0 = ", 5.0 / 1.0)


def do_round(number, precision = None):
    # `round` uses "banker's rounding", to closest even number
    print(f"round({number}, {precision}) = {round(number, precision)}")
    print(f"round(-{number}, {precision}) = {round(-number, precision)}") # Also round the negative number

quotient = 3 / 2
print(f"{quotient = }")

print(f"math.trunc({quotient}) = {math.trunc(quotient)}")  # chops off fractional part
print(f"math.trunc(-{quotient}) = {math.trunc(-quotient)}")

print("\nRounding:")
do_round(1.4)
do_round(1.5)
do_round(1.6)
do_round(2.4)
do_round(2.5)
do_round(2.6)
do_round(34.567, 3)
do_round(123.450, 1)

print(5 % 1.1)  # mod accepts float divisors!

print("\n--- Numeric Type Promotion in Equality Checks ---")
# Python promotes numbers in the "numeric tower" (int -> float -> complex) for comparisons.

# int is promoted to float
print(f"10 == 10.0 is {10 == 10.0}")

# bool is promoted to int (1), then to float (1.0)
print(f"True == 1.0 is {True == 1.0}")

# For unrelated types, no promotion occurs and the result is False.
print(f"'1' == 1 is {'1' == 1}")

print(f"{7//2 = }")
print(f"{-7//2 = }")