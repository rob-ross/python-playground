import pathlib


def glob1() -> None:
    directory = pathlib.Path("directory")
    match = list(directory.glob("*URGENT*.txt", case_sensitive=False))
    print(match)
    print(len(match))
    
    

if __name__ == '__main__':
    glob1()
    