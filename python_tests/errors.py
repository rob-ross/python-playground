
class BetterError(Exception):
    def __init__(self, message):
        super().__init__(message)

def raise_new() -> None:
    try:
        raise ValueError("this will be replaced")
        print()
    except ValueError as ve:
        raise BetterError("better error message").with_traceback(ve.__traceback__) from None

def main() -> None:
    raise_new()

if __name__ == '__main__':
    main()