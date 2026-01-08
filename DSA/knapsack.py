
"""The Knapsack Problem is a classic problem in combinatorial optimization and computer science. 
It comes in several flavors, but the core idea is the same: you have a set of items, each with a weight and a value, 
and a knapsack that can carry a limited weight. The goal is to choose a subset of items that maximize total value 
without exceeding the weight limit."""
from bisect import bisect_right

from itertools import combinations

WEIGHT = 0
VALUE = 1

def optimum_value(items: list[tuple[int, int]], max_weight: int)-> tuple[int, set[tuple[int, int]]]:
    """
    multiple sorts - multi-start greedy
    These are the ones that matter most (empirically and theoretically):
    1 Value density (what you already have)
    2 Raw value descending
    3 Weight ascending
    4 Value − λ·weight (linear tradeoff)
        score = value − λ * weight
        λ = average_value / average_weight or λ ∈ {0.5, 1.0, 2.0}

    5 Randomized perturbations of density
        perturbed_density = (value / weight) * (1 + ε)
        ε ∈ Uniform(-0.05, +0.05) Use a different ε for each item.
        epsilon = random.uniform(-delta, +delta)  # python code

    6 Weight-descending (heavy items first)
    
    After building a solution, try removing each item once and greedily refilling
    """
    items.sort(key=lambda x: (x[VALUE]/x[WEIGHT], -x[WEIGHT], x[VALUE]), reverse=True)

    max_set = set()
    max_value = 0
    for i, item in enumerate(items):
        if item[WEIGHT] > max_weight:
            continue
        curr_set = set()
        curr_value = item[VALUE]
        curr_weight = item[WEIGHT]
        curr_set.add(item)
        for j in range(i + 1, len(items)):
            # add items until weight is reached
            if items[j][WEIGHT] + curr_weight <= max_weight:
                curr_set.add(items[j])
                curr_value += items[j][VALUE]
                curr_weight += items[j][WEIGHT]
        if curr_value > max_value:
            max_value = curr_value
            max_set = curr_set
            
    return (max_value, max_set)
            


def t1(items: list[tuple[int, int]], max_weight: int):   
    # print(f"items (unsorted): {items}")
    max_value, max_set = optimum_value(items, max_weight)
    print(f"\n{max_weight=}, {items=}")
    print(f"Max value: {max_value}, weight: {sum(map(lambda x: x[WEIGHT], max_set))}, Items: {max_set}")

def t2(items: list[tuple[int, int]], max_weight: int):
    """Find exact solution for knapsack problem. This method exists to create test cases and is only feasible for
    n<40 items
    """
    bestv, bestset = exact_knapsack(items, max_weight)
    print(f"\n{items=}")
    print(f"{bestv=}, {bestset=}")
    

def main():
    # (weight, value)
    t1([ (5, 10), (4, 40), (6, 30), (3, 50)], 10)  # bestv=90, bestset={(4, 40), (3, 50)}

    t1([ (5, 50), (4, 40), (6, 60) ], 9)  # bestv=90, bestset={(5, 50), (4, 40)}    
    
    t1([ (2, 3), (3, 4), (4, 5), (5,8) ], 5)  # bestv=8, bestset={(5, 8)}    
    
    t1([(6, 60), (5, 50), (4, 40)] , 10)  # bestv=100, bestset={(4, 40), (6, 60)}

    t1([(6, 60), (5, 50), (4, 70)], 10)  # bestv=130, bestset={(6, 60), (4, 70)}

    t1([(8, 8), (3, 6), (4, 7)], 8)  # bestv=13, bestset={(4, 7), (3, 6)}

    t1([(6, 60), (5, 50), (3, 40), (2, 35), (2, 30),], 10)  # bestv=125, bestset={(6, 60), (2, 35), (2, 30)}

    t1([(6, 30), (3, 14), (4, 16), (2, 9), (5, 20),], 10)  # bestv=46, bestset={(6, 30), (4, 16)}

    t1([(8, 40), (6, 30), (5, 26), (5, 25), (4, 24),], 10)  # bestv=54, bestset={(6, 30), (4, 24)}

    t1([(6, 60), (5, 49), (5, 49), (4, 40),], 10)  # bestv=100, bestset={(4, 40), (6, 60)}

    t1([(5, 19), (5, 18), (3, 25), (1, 11), (5, 35), (2, 56)], 10)  # bestv=116, bestset={(3, 25), (2, 56), (5, 35)}
    
    t1( [(1, 56), (4, 44), (5, 14), (8, 46), (7, 15), (6, 10), (1, 24)], 10)  # # bestv=126, bestset={(1, 56), (1, 24), (8, 46)}

# join lines; cntl-shift-J


"""
Small toy cases → exact_knapsack()
Medium cases → meet_in_the_middle()
Large cases → you can’t compute exact, just rely on heuristics
"""

def meet_in_middle(items, W):
    """Best for n = 25–40"""
    n = len(items)
    a = items[:n//2]
    b = items[n//2:]
    def all_subsets(arr):
        res = []
        m = len(arr)
        for r in range(m+1):
            for combo in combinations(arr, r):
                w = sum(x[0] for x in combo)
                v = sum(x[1] for x in combo)
                res.append((w,v, set(combo)))
        return res
    A = all_subsets(a)
    B = all_subsets(b)
    # sort and prune B: keep only entries with max value for any weight
    B.sort(key=lambda x: (x[0], -x[1]))
    filtered = []
    maxv = -1
    for w,v,s in B:
        if v > maxv:
            filtered.append((w,v,s))
            maxv = v
    weights = [w for w,_,_ in filtered]
    bestv = 0; bestset = set()
    for wa,va,sa in A:
        if wa > W: continue
        rem = W - wa
        i = bisect_right(weights, rem) - 1
        if i >= 0:
            wb, vb, sb = filtered[i]
            totalv = va + vb
            if totalv > bestv:
                bestv = totalv
                bestset = sa.union(sb)
    return bestv, bestset

def exact_knapsack(items, W):
    """becomes infeasible quickly (n > 20–25)
    """
    best = (0, set())
    n = len(items)
    for r in range(n+1):
        for combo in combinations(items, r):
            w = sum(x[0] for x in combo)
            v = sum(x[1] for x in combo)
            if w <= W and v > best[0]:
                best = (v, set(combo))
    return best

def find_failure(max_items=7, weight_range=(1,8), value_range=(1,60), W=10, tries=100000):
    # generate all small instances up to max_items (but space explodes; we sample)
    import random
    for t in range(tries):
        n = random.randint(3, max_items)
        items = []
        for _ in range(n):
            w = random.randint(weight_range[0], weight_range[1])
            v = random.randint(value_range[0], value_range[1])
            items.append((w,v))
        hv, hset = optimum_value(list(items), W)
        ev, eset = exact_knapsack(items, W)
        if ev != hv:
            print("FOUND FAILURE")
            print("items =", items)
            print("capacity =", W)
            print("heuristic:", hv, hset)
            print("exact    :", ev, eset)
            return items, W, hv, hset, ev, eset
    print("No failure found in tries")
    return None

if __name__ == "__main__":
    # main()
    find_failure()