from typing import Generator, Iterator


def fibonacci_seq(count: int) -> Generator[int, None, None]:
    """Generator returning each fibonacci number in order up to the Nth number given by the argument.
    Implemented using a loop. Starts sequence at 1."""
    prev, next = 1, 0  # this initialization is important
    for _ in range(count):
        prev, next = next, prev + next
        yield next

def fibonacci_seq_recursive(count: int, cur_value: int = 1, next_value: int = 1) -> Iterator[int]:
    """Generator returning each fibonacci number in order up to the Nth number given by the argument.
    Implemented using recursion. Starts sequence at 1"""    
    if count <= 0:
        return
    yield cur_value
    yield from fibonacci_seq_recursive(count - 1, next_value, cur_value + next_value)

        
def fibonacci_n_loop(n: int) -> int:
    """Return the nth fibonacci number using an iterative algorithm. Assumes the "first' fibonacci number is 1, but
    returns 0 if asked for the "zeroeth fibonacci number' """
    prev, cur = 1, 0  # this allows the 0th fib n to be 0 and the 1st to be 1  
    for _ in range(n):
        prev, cur = cur, prev + cur
    
    return cur

def fibonacci_n_recursive(n: int) -> int:
    """Return the nth fibonacci number using a recursive algorithm. Assumes the "first' fibonacci number is 1, but
    returns 0 if asked for the "zeroeth fibonacci number' """
    # base case 
    if n <= 0:
        return 0
    if n ==1:
        return 1
    
    return fibonacci_n_recursive( n - 1) + fibonacci_n_recursive( n - 2)
  
    
    

def t_fib_seq() -> None:
    print("\nFibonacci numbers (fibonacci_seq()):")
    for count in range(0,11):
        print(f"{count}: {list(fibonacci_seq(count))}")

def t_fib_seq_recursive() -> None:
    print("\nFibonacci numbers (fibonacci_seq_recursive()):")
    for count in range(0,11):
        print(f"{count}: {list(fibonacci_seq_recursive(count))}")     

def t_fibonacci_n_loop() -> None:
    N: int = 20
    print(f"\nfirst {N} Fibonacci numbers (fibonacci_n_loop()):")
    sequence = [ fibonacci_n_loop(n) for n in range(N + 1)]
    print(f"n fibonacci(n)")
    print("n:    "+"".join( ( f'{i!s:5}' for i in range(len(sequence) ))))     
    print("f(n): "+ "".join( f'{i!s:5}' for i in sequence ) ) 

    
    
def t_fibonacci_n_recursive() -> None:
    N: int = 20
    print(f"\nfirst {N} Fibonacci numbers (fibonacci_n_recursive()):")
    sequence = [ fibonacci_n_recursive(n) for n in range(N + 1)]
    print(f"{sequence=}")  
    
        
def main() -> None:
    t_fib_seq()
    t_fib_seq_recursive()
    
    # t_fibonacci_n_loop()
    # t_fibonacci_n_recursive()
    
if __name__ == '__main__':
    main()