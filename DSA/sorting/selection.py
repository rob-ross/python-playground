"""Selection sort
Find the smallest unsorted element and add to the end of the sorted list

O(n^2)
Omega(n^2)
"""

from copy import copy

from DSA.sorting.shuffle import fisher_yates_shuffle


def selection_sort(nums: list[int]) -> list[int]:
    for sorted_index in range(len(nums)):
        for unsorted_index in range(sorted_index, len(nums)):
            if nums[unsorted_index]  < nums[sorted_index]:
                #print(f"key={nums[unsorted_index]}, {sorted_index=}, {unsorted_index=}, {nums}")
                nums[sorted_index], nums[unsorted_index] = nums[unsorted_index], nums[sorted_index]
    
    return nums

def selection_sort2(nums: list[int]) -> list[int]:
    """This version forgoes swapping with each new lower value and instead stores the index of the lowest value seen.
    It then swaps once at end of loop"""
    for sorted_index in range(len(nums)):
        smallest_index = sorted_index
        for unsorted_index in range(sorted_index, len(nums)):
            if nums[unsorted_index]  < nums[smallest_index]:
                smallest_index = unsorted_index
                print(f"{sorted_index=}: {unsorted_index=}: {smallest_index=}, key={nums[unsorted_index]}, {nums}")
                # nums[sorted_index], nums[unsorted_index] = nums[unsorted_index], nums[sorted_index]
        nums[sorted_index], nums[smallest_index] = nums[smallest_index], nums[sorted_index]
    return nums

def t1():
    N = 10
    nums = list(range(N + 1))
    shuffled = fisher_yates_shuffle(nums)
    
    sorted_nums = selection_sort2(copy(shuffled))
    
    print(f"shuffled: {shuffled}")
    print(f"sorted:   {sorted_nums}")


def main():
    t1()


if __name__ == '__main__':
    main()