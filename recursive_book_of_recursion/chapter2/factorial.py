

def factorial_iterative(n: int) -> int:
    """Return the factorial of n iteratively."""
    product = 1
    for i in range(1, n + 1):
        product *= i 
    
    return product


def factorial_recursive(n: int) -> int:
    """Return the factorial of n recursively."""
    # base case:
    if n < 1:
        return 1
    
    return n * factorial_recursive(n - 1)
    


def fibonacci_iterative(n: int) -> int:
    """Return the nth fibonacci number iteratively."""
    prev, cur = 1, 0
    for _ in range(n):
        prev,cur = cur, prev + cur
    
    return cur

def fibonacci_recursive(n: int) -> int:
    """Return the nth fibonacci number recursively."""
    # base case:
    if n <= 1:
        return n  # returns 0 or 1
    
    return fibonacci_recursive(n -1) + fibonacci_recursive(n - 2)

def fibonacci_recursive_trace(nthNumber:int, depth:int = 0):
    print(f'{"  " * depth}fibonacci(%s) called.' % (nthNumber))
    if nthNumber < 2:
        # BASE CASE
        print(f'{"  " * depth}base case: Call to fibonacci(%s) returning {nthNumber}' % (nthNumber))
        return nthNumber
    else:
        # RECURSIVE CASE
        print(f'{"  " * depth}Calling fibonacci(%s) and fibonacci(%s).' % (nthNumber - 1, nthNumber - 2))
        result = fibonacci_recursive_trace(nthNumber - 1, depth+1) + fibonacci_recursive_trace(nthNumber - 2, depth+1)
        print(f'{"  " * depth}Call to fibonacci(%s) returning %s.' % (nthNumber, result))
        return result

def display_stack(stack: list) -> None:
    print()
    for item in stack:
        print(item)

def factorial_recursive_as_iterative(n: int) -> int:
    # The explicit call stack, which holds "frame objects". ❶
    call_stack = [] 
    call_stack.append({'returnAddr': 'start', 'number': n}) # "Call" the "factorial() function".  # 2
    return_value = None
    
    while len(call_stack) > 0:
        # The body of the "factorial() function":
        
        display_stack(call_stack)
        
        
        number = call_stack[-1]['number'] # Set number parameter.
        return_addr = call_stack[-1]['returnAddr']
        
        if return_addr == 'start':
            if number == 1:
                # BASE CASE
                return_value = 1
                print(f"{return_value=}")
                call_stack.pop() # "Return" from "function call". # 3
                continue
            else:
                # RECURSIVE CASE
                call_stack[-1]['returnAddr'] = 'after recursive call'
                # "Call" the "factorial() function":
                call_stack.append({'returnAddr': 'start', 'number': number - 1})  # 4
                continue
        elif return_addr == 'after recursive call':
            return_value = number * return_value
            print(f"{return_value=}")    
            call_stack.pop() # "Return from function call". # 5
            continue
    return return_value            
            
            

def t_factorial_iterative():
    print("\ntesting factorial_iterative")

    print(f"factorial(0) = {factorial_iterative(0)}")
    print(f"factorial(1) = {factorial_iterative(1)}")

    print(f"factorial(5) = {factorial_iterative(5)}")
    print(f"factorial(10) = {factorial_iterative(10):,}")

def t_factorial_recursive():
    print("\ntesting factorial_recursive")
    print(f"factorial(0) = {factorial_recursive(0)}")
    print(f"factorial(1) = {factorial_recursive(1)}")
    
    print(f"factorial(5) = {factorial_recursive(5)}")
    print(f"factorial(10) = {factorial_recursive(10):,}")
    

def t_fibonacci_iterative() -> None:
    print("\ntesting fibonacci_iterative")
    first_20 = [fibonacci_iterative(n) for n in range(0,20)]
    print(f"first 20 fibonacci numbers: {first_20}")

def t_fibonacci_recursive() -> None:
    print("\ntesting fibonacci_recursive")
    first_20 = [fibonacci_recursive(n) for n in range(0,20)]
    print(f"first 20 fibonacci numbers: {first_20}")

def t_fibonacci_recursive_trace() -> None:
    print("\ntesting fibonacci_recursive_trace")
    print(f"fibonacci(5) = {fibonacci_recursive_trace(5)}")

def t_factorial_recursive_as_iterative() -> None:
    print("\ntesting factorial_recursive_as_iterative")
    print(f"fibonacci(5) = {factorial_recursive_as_iterative(5)}")



def main():
    t_factorial_iterative()
    t_factorial_recursive()
    t_fibonacci_iterative()
    t_fibonacci_recursive()
    t_fibonacci_recursive_trace()
    t_factorial_recursive_as_iterative()
    
if __name__ == '__main__':
    main()