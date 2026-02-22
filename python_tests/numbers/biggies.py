import math
import decimal
import sys


def iLoveBigNumbers() -> None:
    exp_number = 1e+500
    print(exp_number)

def number_of_digits(n: int) -> int:
    """Returns the number of decimal digits in n."""
    if n == 0:
        return 1
    # For very large numbers, str(n) is slow and limited.
    # Use bit_length approximation: digits approx (bits-1) * log10(2)
    if n.bit_length() > 10000:
        return int((n.bit_length() - 1) * math.log10(2)) + 1
    return len(str(abs(n)))    

def calc_limits():
    # Set precision for Decimal calculations. 100 is a good value for high precision.
    decimal.getcontext().prec = 100

    float_bits = 32
    double_bits = 64
    mac_ldouble_bits = 80 # standard is 128 but Mac os uses 80
    ldouble_bits = 128

    float_exp_bits = 8
    double_exp_bits = 11
    ldouble_exp_bits = 15

    float_max_exp = pow(2, float_exp_bits - 1) - 1
    double_max_exp = pow(2, double_exp_bits - 1) - 1
    ldouble_max_exp = pow(2, ldouble_exp_bits - 1) - 1

    # 1 bit for sign
    float_mantissa_bits = float_bits - 1 - float_exp_bits
    double_mantissa_bits = double_bits - 1 - double_exp_bits
    mac_ldouble_mantissa_bits = mac_ldouble_bits - 1 - ldouble_exp_bits
    ldouble_mantissa_bits = ldouble_bits - 1 - ldouble_exp_bits

    D_2 = decimal.Decimal(2)

    # Correctly calculate max positive value using the formula: (2 - 2**-mantissa_bits) * 2**max_exp
    # Using Decimal for calculations to avoid float overflow and to allow scientific notation printing.
    float_max_positive = (D_2 - D_2**-float_mantissa_bits) * D_2**float_max_exp
    double_max_positive = (D_2 - D_2**-double_mantissa_bits) * D_2**double_max_exp
    mac_ldouble_max_positive = (D_2 - D_2**-mac_ldouble_mantissa_bits) * D_2**ldouble_max_exp
    ldouble_max_positive = (D_2 - D_2**-ldouble_mantissa_bits) * D_2**ldouble_max_exp

    print("calc limits")

    print("Float:")
    print(f"bits:  {float_bits}, exp bits:  {float_exp_bits}, mantissa bits:  {float_mantissa_bits}, max exp:   {float_max_exp}, MPV: {float_max_positive:e}")
    print("Double:")
    print(f"bits:  {double_bits}, exp bits: {double_exp_bits}, mantissa bits:  {double_mantissa_bits}, max exp:  {double_max_exp}, MPV: {double_max_positive:e}")
    print(f"Actual Python float max (sys.float_info.max): {sys.float_info.max}")
    print("Mac Long Double:")
    print(f"bits:  {mac_ldouble_bits}, exp bits: {ldouble_exp_bits}, mantissa bits:  {mac_ldouble_mantissa_bits}, max exp: {ldouble_max_exp}, MPV: {mac_ldouble_max_positive:e}")
    print("IEEE-754 long double:")
    print(f"bits: {ldouble_bits}, exp bits: {ldouble_exp_bits}, mantissa bits: {ldouble_mantissa_bits}, max exp: {ldouble_max_exp}, MPV: {ldouble_max_positive:e}")


    print("\n--- Verification ---")
    # Floating point numbers are not evenly spaced. At the scale of 1e308, the "gap"
    # between representable numbers is massive (~2e292).
    # Adding 100,000 is like adding a grain of sand to the sun; it gets rounded off.
    gap = D_2 ** (double_max_exp - double_mantissa_bits)
    print(f"Gap between max double and next theoretical value: {gap:e}")

    print(f"Max + 100,000 casts to infinity? {float(double_max_positive + 100000) == float('inf')}")

    # To force overflow, you must add roughly half the gap.
    print(f"Max + (Gap/2) casts to infinity? {float(double_max_positive + gap / D_2) == float('inf')}")

# calculate limits of floating point values:
def main() -> None:
    # iLoveBigNumbers()
    calc_limits()

if __name__ == '__main__':
    main()