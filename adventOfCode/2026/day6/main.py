

def load( file_name:str ) -> list[str] :
    result: list[str] = []
    with (open(file_name, "r") as infile):
        for s in infile:
            s = s.rstrip('\n')
            result = s.split(" ")
    
    print(f"buttons: {result}")
    return result


def part1():
    ...


def part2():
    ...


def main():
    ...
    # part1("q1/test1.txt")


if __name__ == '__main__':
    main()