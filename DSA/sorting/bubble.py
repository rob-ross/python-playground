
"""Bubble sort
O(N^2) Worst case when list is in reverse order
Omega(1) Best case when list is already sorted

"""
from copy import copy

from DSA.sorting.shuffle import fisher_yates_shuffle


def bubble_sort(nums: list[int]) -> list[int]:
    """Sort a list of integers in-place using bubble sort algorithm
    
    Args:
        nums (list[int]): List of integers to be sorted
    
    Returns:
        list[int]: Sorted list of integers
    """
    for sorted_index in range(len(nums) - 1, -1, -1):
        swap_count: int = 0
        for unsorted_index in range(0, sorted_index ):
            if nums[unsorted_index] > nums[unsorted_index + 1 ]:
                nums[unsorted_index], nums[unsorted_index + 1] = nums[unsorted_index + 1], nums[unsorted_index]
                swap_count += 1
        if swap_count == 0:
            break

    return nums


def t1():
    N = 10
    nums = list(range(N + 1))
    shuffled = fisher_yates_shuffle(nums)
    
    sorted_nums = bubble_sort(copy(shuffled))
    
    print(f"shuffled: {shuffled}")
    print(f"sorted:   {sorted_nums}")


def main():
    t1()


if __name__ == '__main__':
    main()
    
    
