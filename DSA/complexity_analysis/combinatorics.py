import itertools
from typing import Iterable

import math


def combinatinations(N:int, k:int) -> int:
    """return N choose R, order doesn't count
    N! / (r! * (N-r)!)"""
    return math.comb(N,k)
    
def permutations(N:int, k:int) -> int:
    """Return N pick k, order counts, the number of permutations of K from N
    N! / (N-r)!
    """
    return math.perm(N,k)

def permutations_with_replacement(N: int, k: int) -> int:
    """Return N pick k with replacement.
    Formula: N^k
    """
    return N ** k

def t_combinations():
    value_range = range(101)
    pick: int = 3
    combos = filter( lambda combo_items: sum(combo_items) == 100, itertools.combinations(value_range, pick) )
    print(f"Combinations of 0 to 100, pick {pick}")

    for i, combo in enumerate(combos):
        print(f"{i}: {combo=}, {sum(combo)=}")
        
def t_permutations():
    value_range = range(101)
    pick: int = 3
    perms = filter( lambda perm_items: sum(perm_items) == 100, itertools.permutations(value_range, pick) )
    print(f"Permutations of 0 to 100, pick {pick}")
    
    for i, perm in enumerate(perms):
        print(f"{i}: {perm=}, {sum(perm)=}")
        
        
def t_products():
    line_count = 0
    values = list(range(101))
    for pick in range(1, 5):
        perms = filter( lambda perm_items: sum(perm_items) == 100, itertools.product( values, repeat=pick) )
        print(f"Permutations with replacement of 0 to 100, pick {pick}")
        
        for perm in perms:
            line_count += 1
            print(f"{line_count}: {perm=}, {sum(perm)=}")
            
    print(f"generated {line_count:,} lines.")

def t_count_products():
    values = list(range(101))
    pick = 4
    print(f"Building permutations with replacement of 0 to 100, pick {pick}")
    perms = filter( lambda perm_items: sum(perm_items) == 100, itertools.product( values, repeat=pick) )
    line_count = 0
    for perm in perms:
        line_count += 1
        if line_count % 100_000 == 0:
            print(f"{line_count}: {perm=}, {sum(perm)=}")

    print(f"generated {line_count:,} lines.")

def main():
    N = 100
    k = 4
    # print(f" {N} choose {k} order doesn't count: = {combinatinations(N,k)}")
    # t_combinations()
    # t_permutations()
    # t_products()
    print(f"{permutations_with_replacement(101, 5)=:,}")
    t_count_products()
    
    
if __name__ == '__main__':
    main()