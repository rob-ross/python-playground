from collections import defaultdict

import math

from time import perf_counter

import random

from copy import copy

from DSA.sorting.shuffle import fisher_yates_shuffle


def insertion_sort(nums: list[int], start: int, end: int):
    """Sorts the sublist defined by start and end (inclusive) using Insertion Sort."""
    print(f"{nums}")
    for i in range(start + 1, end + 1):
        key = nums[i]
        j = i - 1
        while j >= start and nums[j] > key:
            nums[j + 1] = nums[j]
            print(f"  {nums}, {key=}, {i=}, {j=}, {nums[j]=}, {nums[j+1]=}")
            j -= 1
        nums[j + 1] = key
        print(f"{nums}")
    return nums

"""
Bentley algorithm:
https://books.google.com/books?id=kse_7qbWbjsC&pg=PA116#v=onepage&q&f=false

for i in [0, n)
    for (j = i; j > 0 && x[j - 1] > x[j]; j--)
        swap(x[j - 1], x[j])
        
"""

# 
def bentley_is_1(nums: list[int]) -> list[int]:
    for i in range(0, len(nums)):
        print(f"{i=},      {nums}")
    
        for j in range(i, 0, -1 ):
            if nums[j - 1] > nums[j]:
                nums[j - 1], nums[j] = nums[j], nums[j - 1]
                print(f" {i=}, {j=},{nums}")
            else:
                break
    return nums     

def bentley_is_2(nums:list[int]):
    for i in range(0, len(nums)):
        key: int = nums[i]
        print(f"{i=}, {key=}, {nums}")        
        j: int = i
        for j in range(i, -1, - 1 ):
            if nums[j - 1] > key:
                nums[j] =  nums[j - 1]
                print(f" {i=}, {j=},{nums}")
            else:
                break
        nums[j] = key
    return nums

def bentley_is_python(nums: list[int], start: int = 0, end: int = None) -> list[int]:
    """Implement Bentley insertion sort isort3 optimized for Python"""
    if end is None:
        end = len(nums) - 1
        
    for i in range(start + 1, end + 1):
        key: int = nums[i]
        # print(f"{i=}, {key=}, {nums}")
        j: int = i
        while j > 0 and nums[j - 1] > key: 
            j -= 1
        # print(f" {i=}, {j=},{nums}")    
        # we want to move all values from j to i right by one position
        if j != i:
            nums[j + 1: i + 1] = nums[j: i] 
            nums[j] = key
    return nums    

def _linear_search(target:int, nums: list[int], start: int, end: int) -> int:
    """Return index of target or where target should be inserted if not present"""    
    j = end + 1
    while j > start and nums[j - 1] > target:
        j -= 1
    return j


def _binary_search(target:int, nums: list[int], start: int, end: int) -> int:
    """In-place binary search. Return index of target or where target should be inserted if not present"""
    mid: int = (start + end) // 2
    while start <= end:
        mid = (start + end ) // 2
        if nums[mid] == target:
            return mid
        if target < nums[mid]:
            end = mid - 1
        else:
            start = mid + 1
            mid += 1  # target is after the mid index
    
    return mid

def binary_is(nums: list[int], start: int = 0, end: int = None) -> list[int]:
    """Bentley insertion sort isort3 optimized for Python, but using binary search to determine where in the sorted
    half to insert the key. This can improve performance to O(n log n) for finding the insertion index for each element,
    but because elements after this index still need to be moved down/swapped, worst case is still O(n^2)."""
    length = len(nums)
    
    if end is None:
        end = length - 1
    
    for i in range(start + 1, end + 1):
        key: int = nums[i]
        # print(f"{i=}, {key=}, {nums}")
        if key >= nums[ i - 1]:
            continue  # key is larger than largest value of sorted part, so leave it as-is.
        j: int
        # if length <= 10 we do a normal scan and compare, otherwise we do a binary search.
        if length > 10:
            j = _binary_search(key, nums, start, i)    
        else:
            j = i
            while j > 0 and nums[j - 1] > key:
                j -= 1            
            
        # print(f" {i=}, {j=},{nums}")    
        # we want to move all values from j to i right by one position
        nums[j + 1: i + 1] = nums[j: i]
        nums[j] = key
    return nums

def find_optimal_len_for_bin_search():
    """Iterate over increasing larger lists to determine at what length it's more advantageous to search for a value
    using binary search vs linear scan.
    A lot of work to find out the optimal crossover is about 10, which is what I had estimated
    """
    max_length = 50
    repetition_count = 1_000_000
    stats: dict[int, dict[str, float]] = {}
    stats_averages: dict[str, list[int]] = defaultdict(lambda: list())
    for target_type in ["best", "average", "worst", "random"]:
        for i in range(1, max_length + 1):
            nums = [ j * 10 for j in range(i + 1)]
            length = len(nums)
            target: int = -1
            match target_type:
                case "best":
                    target = nums[ (length - 1) // 2]  # best case finds at first midpoint index
                case "average":
                    # ideally this results in half the max bifurcations possible
                    target = nums[ math.floor(2**(math.log2(length) / 2)) ]
                case "worst":
                    target = -1  # not in list
                case "random":
                    target = random.choice(nums) + random.randint(-1, 1)
            
            
            start_time = perf_counter()
            for _ in range(repetition_count + 1):
                index = _binary_search(target, nums, 0, length - 1)
            
            elapsed = perf_counter() - start_time
            stats[i] = {"binary": elapsed, "binary_target": target}
            
            
            match target_type:
                case "best":
                    target = nums[ length - 1] + 1
                case "average":
                    target = nums[ (length -1) // 2 ]
                case "worst":
                    target = -1
                # case "random":
                #     target = random.choice(nums) + random.randint(-1, 1)
            
            start_time = perf_counter()
            for _ in range(repetition_count + 1):
                index = _linear_search(target, nums, 0, length - 1)
            
            elapsed = perf_counter() - start_time
            stats[i]["linear"] = elapsed
            stats[i]["linear_target"] = target
        
        found_crossover = False
        trailing_lines = 3
        print(f"\n* * * Target Type: {target_type}")
        print(f"{'-' * 40}")
        for k in stats:
            print(f"{k}: {stats[k]}")
            if stats[k]["binary"] < stats[k]["linear"]:
                if not found_crossover:
                    # only print once
                    found_crossover = True
                    print(f"    * * * Crossover reached! * * * ")
                    stats_averages[target_type].append(k)
            else:
                found_crossover = False

    print()
    for k in stats_averages:
        sak = stats_averages[k]
        avg = int(sum(sak)/ len(sak))
        print(f"{k:9}: avg: { avg:3} {sak}")
        stats_averages[k] = [avg]  # we replace the individual data points with the aggregate average value
        
    # heuristic. random counts for 10%, worst for 50%, and best/average for 20% each     
    if "best" not in stats_averages:
        stats_averages["best"] = [1]
    weighted_score = 0.3 * stats_averages["random"][0] + 0.35 * stats_averages["worst"][0] + 0.05 * stats_averages["best"][0] + 0.3 * stats_averages["average"][0]     
    print(f"{weighted_score=}")
    """
    average  : avg:   7 [2, 4, 11, 13]
    worst    : avg:   2 [1, 4]
    random   : avg:  22 [1, 6, 10, 14, 17, 20, 25, 27, 31, 37, 41, 46]
    weighted_score=9.45
    """
    
    # average  : avg:   7 [2, 4, 11, 13]
    # worst    : avg:   2 [1, 4]
    # random   : avg:  22 [1, 6, 10, 14, 17, 20, 25, 27, 31, 37, 41, 46]
    # weighted_score=9.45

def t_linear_search():
    N: int = 20
    nums = list(range(N + 1))
    target = random.sample(nums, 1)[0]
    
    index = _linear_search(target, nums, 0, len(nums) - 1 )
    print(f"searching for {target} in {nums}")
    print(f"{index=}")
    
    target = -13
    index = _linear_search(target, nums, 0, len(nums) - 1 )
    print(f"searching for {target} in {nums}")
    print(f"{index=}")
    
    target = 13
    index = _linear_search(target, nums, 0, len(nums) // 2 )
    print(f"searching for {target} in [0, {len(nums) // 2}] of {nums}")
    print(f"{index=}")
    
    target = 5
    index = _linear_search(target, nums, 10, len(nums) - 1 )
    print(f"searching for {target} in [10, {len(nums) - 1 }] of {nums}")
    print(f"{index=}")    

def t_binary_search():
    N: int = 20
    nums = list(range(N + 1))
    target = random.sample(nums, 1)[0]
    
    index = _binary_search(target, nums, 0, len(nums) - 1 )
    print(f"searching for {target} in {nums}")
    print(f"{index=}")
    
    target = -13
    index = _binary_search(target, nums, 0, len(nums) - 1 )
    print(f"searching for {target} in {nums}")
    print(f"{index=}")
    
    target = 13
    index = _binary_search(target, nums, 0, len(nums) // 2 )
    print(f"searching for {target} in [0, {len(nums) // 2}] of {nums}")
    print(f"{index=}")
    
    target = 5
    index = _binary_search(target, nums, 10, len(nums) - 1 )
    print(f"searching for {target} in [10, {len(nums) - 1 }] of {nums}")
    print(f"{index=}")
    

def t1():
    N: int = 20
    nums = fisher_yates_shuffle(list(range(N+1)))
    
    sorted_nums = binary_is(copy(nums),)
    
    print(f"unsorted: {nums}")
    print(f"  sorted: {sorted_nums}") 
 
    
def main():
    pass
    # t_binary_search()
    # t_linear_search()
    # t1()
    # find_optimal_len_for_bin_search()

if __name__ == '__main__':
    main()