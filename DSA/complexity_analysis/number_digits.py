import sys


def number_digits(n: int):
    s = str(n)
    answer = 0
    exp = 1
    for c in s[::-1]:
        answer += int(c) * exp
        exp *= 10
    return answer

def to_upper(s: str):
    result = []
    for c in s:
        result.append(c.upper())
    return "".join(result)

operations: int = 0

def to_int(s: list[str]):
    global operations
    answer = 0
    exp = 1
    operations +=2  # assignment to answer, assignment to exp
    operations += len(s)  # for list copy
    for c in s[::-1]:
        operations += 1  # for assignment to c
        answer += int(c) * exp
        operations += 4  # for conversion to int, multiplication, addition, assignment to answer
        exp *= 10
        operations += 2  # for multiplication, assignment to exp
        operations += 1  # for return (professor counts this as an operation)
    return answer


def t_to_int():
    """Test to_int() with strings from length 1 to about 100,000"""
    global operations
    sys.set_int_max_str_digits(1_000_000)
    test_data = ["1"]
    for i in range(1, 100):
        test_data.append("1" * 1000 * i)
    
    prev_len = 0
    for s in test_data:
        prev_operations = operations
        operations = 0
        answer = to_int(list(s))
        print(f"{len(s)=}, {operations=:_}, {operations - prev_operations} new operations for increase in N of {len(s) - prev_len}")
        prev_len = len(s)
        

def main():
    print(f"answer = {number_digits(12345)=}")
    print(f"result = {to_upper('is complexity analysis a philosophical endeavor?')=}")
    print(f"answer = {to_int([c for c in '1234567890'])=}")
    
    t_to_int()

if __name__ == '__main__':
    main()
