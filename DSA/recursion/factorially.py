from functools import cache


@cache
def factorial_recursive(n: int) -> int:
    """Calculate the factorial of a number using recursion."""
    # base case:
    if n == 0:
        return 1
    
    return n * factorial_recursive(n - 1)

def factorial_loop(n: int) -> int:
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def fibonacci_recursive(n: int) -> int:
    """Calculate the nth Fibonacci number using recursion."""
    # base case:
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_loop(n: int) -> int:
    current, prev = 0,1
    for i in range(1, n + 1):
        current, prev = current + prev, current
        
    return current


def t_factorial():
    N: int = 10
    print(f"Testing factorial_recursive")
    for n in range(N):
        result = factorial_recursive(n)
        print(f"Factorial of {n} is {result}")
    
    print(f"\nTesting factorial_loop")
    for n in range(N):
        result = factorial_loop(n)
        print(f"Factorial of {n} is {result}")


def t_fibonacci():
    N: int = 10
    print(f"\nTesting fibonacci_recursive")
    for n in range(N):
        result = fibonacci_recursive(n)
        print(f"{n}th Fibonacci num is {result}")
        
    print(f"\nTesting fibonacci_loop")
    for n in range(N):
        result = fibonacci_loop(n)
        print(f"{n}th Fibonacci num is {result}")

def main():
    # t_factorial()
    t_fibonacci()

if __name__ == '__main__':
    main()