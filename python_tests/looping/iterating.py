import random


def remove_during_iteration(items:list[int]):
    """ The enumeration index is broken because we keep changing the size of the list"""

    print("\nIterating int list and removing odd numbers during iteration (unsafe)")
    for i, item in enumerate(items):
        print(f"{i} {items=}")
        if item % 2:
            print(f"   removing {item}")
            items.remove(item)
            print(f"   {items=}")
    print(f"{items=}")


def t_remove_during_iteration():
    items = [1,2,3,4,5]
    remove_during_iteration(items)
    
    remove_during_iteration([2,3,4,5,6,7])
    
    items = [2,3,4,5,6,7] 
    random.shuffle(items)
    remove_during_iteration(  items )
    
    items = [ 2,2,3,3,4,4,5,5,6,6,7,7 ]  # shows issue with removing items during iteration
    remove_during_iteration(items)

    
def main():
    t_remove_during_iteration()


if __name__ == '__main__':
    main()        