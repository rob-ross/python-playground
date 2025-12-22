"""
Number scramble is a two player game. The number 1-9 are displayed on the board. Each player puts a marker and "claims"
a number. The goal is to pick 3 numbers that sum to 15. If all numbers have been claimed and no one has numbers that
add to 15 the game is a draw.
Here we just want to use combinations to see what sets of numbers sum to 15. 

Magic constant
For a normal magic square using the numbers 1 to n², the magic constant is:

        n( n^2 + 1 )
M=      ------------
            2

For a 3x3 square, n = 3, M= 3 * (3^2 + 1) / 2	= 3 * (9 + 1)/2 = 3*10/2= 30/2 = 15
 
The center of a magic square must be the average of the numbers in the square. For 3x3 square, numbers are 1-9,
so average is 

"""
import math

from collections.abc import Sequence

from itertools import combinations

def count_all_subsets_of_size_n(set_size: int , subset_size: int) -> int:
    return math.comb(set_size, subset_size) 
    
def count_valid_magic_subsets(numbers: Sequence[int], n:int) -> int:
    valid_subsets = 0
    
    number_list: list[int]
    if isinstance(numbers, list):
        number_list = numbers
    else:
        number_list = list(numbers)
        
    set_size = len(number_list)
    num_subsets = count_all_subsets_of_size_n(set_size, n)
    print(f"set size={set_size:3}, num subsets of {n:2}-items: {num_subsets:12,}, ", end='')
    magic_number = compute_magic_constant(n)
    n_is_even = set_size % 2 == 0
    check_parity = n_is_even and set_size > 3
    complement_sum = compute_complement_sum(n)
    for subset in combinations(number_list, n):
        if sum(subset) == magic_number:
            if check_parity:
                # omit this subset if there are not complementary pairs
                for i, x in enumerate(subset, 1):
                    if i > n / 2:
                        valid_subsets += 1
                        break  # we only have to check the first half, because halfway through we have verified all pairs
                    #print(f"checking {complement_sum} - {x} = {complement_sum - x} in {subset=},{abs(complement_sum - x) not in subset}")
                    if abs(complement_sum - x) not in subset:
                        break
            else:            
                valid_subsets += 1
            #print(f"sum({subset}) = {magic_number}")
    
    print(f"{valid_subsets:10,} subsets that sum to {magic_number:4,}.")       
    return valid_subsets
    
def count_subsets_summing_to(numbers: Sequence[int], subset_size: int, sum_goal: int) -> int:
    valid_solutions = 0
    subset: tuple[int, ...]
    number_list: list[int] = list(numbers)
    num_subsets = count_all_subsets_of_size_n(len(number_list), subset_size)
    print(f"set size={len(number_list):3}, num subsets of {subset_size:2}-items: {num_subsets:12,}, ", end='')

    for subset in combinations(number_list, subset_size):
        if sum(subset) == sum_goal:
            valid_solutions += 1
            print(f"sum({subset}) = {sum_goal}")
    
    print(f"{valid_solutions:10,} subsets that sum to {sum_goal:4,}.")
    return valid_solutions

"""
set size=  9, num subsets of  3-items:           84,          8 subsets that sum to   15.
set size= 16, num subsets of  4-items:        1,820,         86 subsets that sum to   34.
set size= 25, num subsets of  5-items:       53,130,      1,394 subsets that sum to   65.
set size= 36, num subsets of  6-items:    1,947,792,     32,134 subsets that sum to  111.
set size= 49, num subsets of  7-items:   85,900,584,    957,332 subsets that sum to  175.
set size= 64, num subsets of  8-items: 4,426,165,368, 35,154,340 subsets that sum to  260.
"""
    
    


def sum_subsets(numbers: Sequence[int], subset_size:int):
    i: int = 0
    for i, subset in enumerate(combinations(numbers, subset_size), 1):
        subset_sum = sum(subset)
        print(f"sum{subset} = {subset_sum}")
    print(f"{i} subsets of size {subset_size}")


def sum_first_n_integers(n:int) -> int:
    """n*(n+1)/2"""
    return int( (n**2 + n)/ 2)

def compute_magic_constant(n: int) -> int:
    """The magic number (also called the magic constant) is the common sum that every row, every column, and 
    the two main diagonals must equal in a magic square.
    n(n^2+1)/2
    """
    return int( (n**3 + n) / 2)


def compute_mean_entry(n:int) -> int:
    """Return the value of the center square for a magic square of dimensions nxn, where n is odd, 
    using numbers 1-n**2 inclusive for the computation.
    This is the average value of all the numbers in the nxn square
    It is a requirement of a magic square that the center value be the average of all numbers. 
    This value is only meaningful for odd-order squares
    """
    return int( (n**2 + 1) / 2)


def compute_complement_sum(n:int) -> int:
    return n**2 + 1


def magic_range(n:int) -> range:
    """ 
    :param n: magic square dimension, for an nxn magic square
    :return: range from 1 to n^2 inclusive. (range is range(1, n**2 + 1))
    """
    return range(1, n**2 + 1)

def count_magic_tuples(n:int) -> int:
    """Return the number of subsets of size n from the set of integers from 1-n**2 (inclusive) that sum to the magic
    number constant for this nxn magic square.
    """
    num_magic_subsets = count_valid_magic_subsets(magic_range(n), n)
    return num_magic_subsets

def display_num_subsets(n:int = 3):
    for n in range(1, n + 1):
        set_size = n**2
        num_subsets = count_all_subsets_of_size_n(set_size, n)
        print(f"n:{n:3} set size={set_size:3}, num subsets of {n:2}-items: {num_subsets:<12,}")


def main() -> None:

    # display_num_subsets(10)
    """
    n:  1 set size=  1, num subsets of  1-items: 1           
    n:  2 set size=  4, num subsets of  2-items: 6           
    n:  3 set size=  9, num subsets of  3-items: 84          
    n:  4 set size= 16, num subsets of  4-items: 1,820       
    n:  5 set size= 25, num subsets of  5-items: 53,130      
    n:  6 set size= 36, num subsets of  6-items: 1,947,792   
    n:  7 set size= 49, num subsets of  7-items: 85,900,584  
    n:  8 set size= 64, num subsets of  8-items: 4,426,165,368
    n:  9 set size= 81, num subsets of  9-items: 260,887,834,350
    n: 10 set size=100, num subsets of 10-items: 17,310,309,456,440
"""
    print()
    for n in range(1, 9):
        # larger than 7 kills the cpu
        ...
        count_magic_tuples(n)

    print()
    # sum_subsets(magic_range(3), 3)
    #count_magic_tuples(4)
    
if __name__ == '__main__':
    main()