from typing import Generator


def fibonacci_seq(count: int) -> Generator[int, None, None]:
    """Generator returning each fibonacci number in order up to the Nth number given by the argument."""
    prev, next = 1, 0
    for _ in range(count):
        prev, next = next, prev + next
        yield next
        
    

def t_fib_seq() -> None:
    print("Fibonacci numbers:")
    for count in range(1,11):
        print(f"{count}: {list(fibonacci_seq(count))}")
        
        
def main() -> None:
    t_fib_seq()
    
if __name__ == '__main__':
    main()