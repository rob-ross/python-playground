import random


def bogo_sort(list_: list):
    """
    Expected Time Complexity: O(n * N!)
    Best case:  O(N) - to scan the list once and determine it was sorted
    Worst case: O(infinity). For 10 elements, you must roll 3 * N! to have a 95% chance of seeing a sorted list.
    4.6 * N! to have 99% chance you have seen a sorted list. 
    
    Expected ranges:
    n = 5 to 8: Finishes almost instantly.
    n = 10: Takes a few seconds (3.6 million permutations).
    n = 12: Might take a few minutes or hours (479 million permutations).
    n = 15: You might be waiting for days.
    n = 52: The heat death of the universe will happen first.
    
    """
    def check_sorted(): 
        for i in range(len(list_) - 1):
            if list_[i] > list_[i + 1]:
                return False
        return True
    
    attempt_num = 0
    while not check_sorted():
        attempt_num += 1
        print(f"attempt {attempt_num:<5,}: list not sorted: {list_}")
        random.shuffle(list_)
    
    return list_


def t_bogo_sort():
    n = 10
    list1 = [i for i in range(1, n + 1)]
    random.shuffle(list1)
    assert bogo_sort(list1) == sorted(list1)
    print(f"Sorted list: {bogo_sort(list1)}")
    
    
def main():
    t_bogo_sort()
    
if __name__ == '__main__':
    main()    