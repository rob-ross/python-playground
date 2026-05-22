from collections import Counter


def repr_dict(counter):
    print(f"counter size={len(counter)}, {counter}")


def t1()->None:
    str_counter: dict[str,int] = Counter()
    repr_dict(str_counter)
    
    str_counter.__setitem__("foo", 1)
    repr_dict(str_counter)
    
    str_counter.__setitem__("bar", 0)
    repr_dict(str_counter)
    
    str_counter.__setitem__("foo", 0)
    repr_dict(str_counter)
    
    print(f"str_counter['yellow'] = {str_counter['yellow']}")
    
def main()-> None:
    t1()

if __name__ == '__main__':
    main()



