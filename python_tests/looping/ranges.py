
def loop_backwards1():
    """Range from N to 0, step -1"""
    
    N: int = 3

    for i in range(N, 0, -1):
        print(f"{i=}")

    """
    Outputs:
    i=3
    i=2
    i=1
    
    Ends early because end argument is always exclusive, even when step is negative!
    """
    
def loop_backwards2():
    N: int = 3
    for i in range(N, -1, -1):
        print(f"{i=}")
    
    """
    Outputs:
    i=3
    i=2
    i=1
    i=0
    
    because end = -1, one less than desired stop index of 0
    """
    
def main():
    loop_backwards1()  # doesn't print all values, short by 1
    loop_backwards2()  # prints all output values


if __name__ == '__main__':
    main()