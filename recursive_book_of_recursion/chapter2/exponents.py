import math
import sys

import timeit


def exponent_by_iteration(a, n):
    result = 1
    for _ in range(n):
        result *= a
    return result

def t_exponentByIteration() -> None:
    print("\nexponentByIteration:")
    print(exponent_by_iteration(3, 6))
    print(exponent_by_iteration(10, 3))
    print(exponent_by_iteration(17, 10))


def exponent_by_iteration_log_n(a, n):
    pass

def sqm(x, n):
    res = 1
    for c in f'{n:0b}':
        res *= res
        if c == '1': res *= x
    return res

# for n in range(10):
#     print(n, sqm(2, n), 2 ** n)
    
def fpow(x, n):
    res = 1
    p = x
    while n:
        n, r = divmod(n, 2)
        if r: res *= p
        p *= p
    return res

# for n in range(10):
#     print(n, fpow(2, n), 2 ** n)


def mul_by_add(a, b):
    n = b.bit_length()
    result = 0
    for i in range(n-1, -1, -1):
        m = b >> i
        result += result
        if m % 2:
            result += a
    return result

# for j in range(10): print(mul_by_add(5, j))

def exponent_by_recursion(a, n) -> int:
    """
    power rule:   (a^m)^n = a^(m*n)
    product rule: a^n × a^m = a^(n + m)
   
    a^n = (a^(n/2))^2 if n is even. 
    
    if n is odd, a^n = a^( (n-1) + 1) = a^(n - 1) * a, let m = n-1, therefore m is even
    since m is even, the power rule gives us a^m =   (a^(m/2))^2, and a^n =  (a^((n-1)/2))^2 * a.
    
    """
    # base case
    if n == 2:
        return a * a
    if n == 1:
        return a
    
    if n % 2:
        #  n is odd
        m = n - 1
        base = exponent_by_recursion(a, m//2)
        return base * base * a  # (a^((n-1)/2))^2 * a
    else:
        # n is even
        base = exponent_by_recursion(a, n//2)
        return base * base  # (a^(n/2))^2 


def exponentWithPowerRule(a, n):
    # Step 1: Determine the operations to be performed.
    opStack = []
    while n > 1:
        if n % 2 == 0:
            # n is even.
            opStack.append('square')
            n = n // 2
        elif n % 2 == 1:
            # n is odd.
            n -= 1
            opStack.append('multiply')
    
    # Step 2: Perform the operations in reverse order.
    result = a # Start result at `a`.
    while opStack:
        op = opStack.pop()
        
        if op == 'multiply':
            result *= a
        elif op == 'square':
            result *= result
    
    return result

def t_exponent_by_recursion() -> None:
    print("\nexponent_by_recursion:")
    print(exponent_by_recursion(3, 6))
    print(exponent_by_recursion(10, 3))
    print(exponent_by_recursion(17, 10))

def t_exponent_by_recursion2() -> None:
    # let's time 2 ^(2^900)!!! recursively
    a = 2
    n = 2**32
    num_trials = 1
    print(f"\ncalling exponent_by_recursion({a}, {n:,}) {num_trials:,} times...")
    t3 = timeit.timeit(lambda: exponent_by_recursion(a, n), number=num_trials)
    print(f"exponent_by_recursion: {t3:.2f} seconds")
    
def t_fpow() -> None:
    a = 2
    exp = 32
    n = 2**exp
    num_trials = 1
    # result = fpow(a, n)
    print(f"\ncalling fpow({a}, {n}) {num_trials:,} times...")
    t = timeit.timeit(lambda: fpow(a, n), number=num_trials)
    print(f"exponent_by_recursion: {t:.2f} seconds")    



def t_time() -> None:
    a: int = 3
    n: int = 2000
    num_trials = 100_000
    print(f"calling exponent_by_iteration({a}, {n}) {num_trials:,} times...")
    t1 = timeit.timeit(lambda: exponent_by_iteration(a, n), number=num_trials)
    
    print(f"calling exponent_by_recursion({a}, {n}) {num_trials:,} times...")
    t2 = timeit.timeit(lambda: exponent_by_recursion(a, n), number=num_trials)
    
    print(f"\ntime to evaluate {a}**{n} {num_trials:,} times: ")
    print(f"exponent_by_iteration: {t1:.2f} seconds")
    print(f"exponent_by_recursion: {t2:.2f} seconds")
    
    # let's time 2 ^(2^900)!!! recursively
    a = 2
    n = 2**900
    print(f"\ncalling exponent_by_recursion({a}, {n}) {num_trials:,} times...")
    t3 = timeit.timeit(lambda: exponent_by_recursion(a, n), number=num_trials)
    print(f"exponent_by_recursion: {t3:.2f} seconds")


def number_of_digits(n: int) -> int:
    """Returns the number of decimal digits in n."""
    if n == 0:
        return 1
    # For very large numbers, str(n) is slow and limited.
    # Use bit_length approximation: digits approx (bits-1) * log10(2)
    if n.bit_length() > 10000:
        return int((n.bit_length() - 1) * math.log10(2)) + 1
    return len(str(abs(n)))


def main():
    # t_time()
    # t_exponent_by_recursion2()    
    # t_fpow()
    
    print("Calculating 2**(2**32)...")
    result = exponent_by_recursion(2, 2**32)
    
    # sys.set_int_max_str_digits(4400)
    # print(f"{result=:,}")
    
    digits = number_of_digits(result)
    print(f"Result has {result.bit_length():,} binary digits, and {digits:,} decimal digits")
    """
    Calculating 2**(2**32)...
    Result has 4,294,967,297 binary digits, and 1,292,913,987 decimal digits
    # that's 512 MB just for this binary number in memory. Converted to a string it's 2.5 GB. 
    """

    """
    calling exponent_by_recursion(2, 2,147,483,648) 1 times...
    exponent_by_recursion: 10.80 seconds
    
    calling fpow(2, 2147483648) 1 times...
    exponent_by_recursion: 22.89 seconds
    """

if __name__ == '__main__':
    main()
