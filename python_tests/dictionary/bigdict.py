



def t_big_dict(n:int)->None:
    my_dict: dict[int, str] = {}
    
    for i in range(n):
        my_dict[i] = f"hello{i}"
        
    test_strings: list[str] = [ f"hello{i}" for i in range(n)]  
    
    # print(f"my_dict: {my_dict}")
    # print(f"test_strings: {test_strings}")
        
    assert all( map(lambda e: my_dict[e[0]] == e[1], enumerate(test_strings) ))
    print(f"finished, added {len(my_dict)} strings.")

def main():
    t_big_dict(10_000_000)


if __name__ == '__main__':
    main()
    
    