from enum import Flag, IntFlag, auto


def enum_flag() -> None:
    class Color(Flag):
        RED = auto()
        GREEN = auto()
        BLUE = auto()
    
    print(f"{type(Color.BLUE)=}")
    purple: Color = Color.RED | Color.BLUE
    print(f"{type(purple)=}")

    white = Color.RED | Color.GREEN | Color.BLUE
    print(Color.GREEN in purple)
    
    print(Color.GREEN in white)
    
    print(purple in white)
    
    print(white in purple)
    

    
def whats_your_flag() -> None:
    class Color(IntFlag):
        RED = auto()  # starts at 1
        GREEN = auto() # 2
        BLUE = auto() # 4
        YELLOW = auto() # 8
    # Note, values are separated by whitespace.
    print()
    print(~Color.YELLOW, end=" ") # 7
    print(Color.GREEN | Color.RED,end=" ") # 3
    new_color = Color.RED + 1  # 2
    print(new_color ^ Color.GREEN, end="")  # 2 ^ 2
    
    print(f"\n{Color.GREEN + 0=}")
    print(f"{Color.BLUE + 0=}")
    print(f"{Color.YELLOW + 0=}")




def main():
    enum_flag()
    whats_your_flag()


if __name__ == '__main__':
    main()