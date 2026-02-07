from typing import Iterator


def countDownAndUp(number):
    print(number)
    if number == 0:
        # BASE CASE
        print('Reached the base case.')
        return
    else:
        # RECURSIVE CASE
        countDownAndUp(number - 1)
        print(number, 'returning')
        return



"""
countdown (easy, builds confidence)
flatten nested lists (teaches yield from really well)
DFS tree traversal (the classic use case)
"""

def countdown(n: int, step: int = 1) -> Iterator[int]:
    """Yields integers from n down to 0 (inclusive) recursively"""
    if step <= 0:
        raise ValueError("step must be a positive integer")
    
    if n < 0:
        return
    if n == 0:
        yield 0
        return
    yield n
    yield from countdown(n - step, step)
        
    

def t_countdown() -> None:
    print(list(countdown(3)))  # prints [3, 2, 1, 0]
    
    print(list(countdown(0)))  # prints [0]
    
    print(list(countdown(-1)))  # prints []

    print(list(countdown(10, 2)))  # prints [10, 8, 6, 4, 2, 0]   


def main():
    countDownAndUp(3)
    t_countdown()


if __name__ == '__main__':
    main()