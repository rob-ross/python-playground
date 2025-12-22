

def iKnowWhatATupleIs() -> None:
    a = (1,)
    b = (2, [1,2,3])
    d = {}
    
    try:
        d[a] = "f"
        print(d[a], end="")
    except Exception:
        print("b", end="")
    try:
        d[b] = "g"
        print(d[b], end="")
    except Exception:
        print("a", end="")
        

def main() -> None:
    iKnowWhatATupleIs();
    
    
if __name__ == '__main__':
    main()