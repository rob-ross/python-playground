import typing

@typing.overload
def foo(x: str) -> str:
    print("str", x)
    return x + "a"

@typing.overload
def foo(x: int) -> int:
    print("int", x)
    return x + 1

def foo(x):
    print("default", x)
    return x

def main() -> None:
    foo(10)

if __name__ == '__main__':
    main()
    