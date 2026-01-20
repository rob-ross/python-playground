from DSA.sorting.shuffle import fisher_yates_shuffle, verify_is_sorted


def merge_by_indices(nums: list[int], left_start: int, left_end: int, right_start:int, right_end: int) -> list[int]:
    """ Merge the sublists bounded by the argument indices. Merges in-place."""
    
    left_index = left_start
    right_index = right_start
    merged = []
        
    while left_index <= left_end and right_index <= right_end:
        if nums[left_index] <= nums[right_index]:
            # we fill the sublist to the left, so this is already in the correct position
            merged.append(nums[left_index])
            left_index += 1
        else:
            merged.append(nums[right_index])
            right_index += 1                
    
    if left_index <= left_end:
        merged.extend(nums[left_index:left_end + 1])
    if right_index <= right_end:
        merged.extend(nums[right_index: right_end + 1])
        
    nums[left_start : right_end + 1] = merged
        
    return nums

def insertion_sort_range(nums: list[int], start: int, end: int) -> None:
    """Sorts the sublist defined by start and end (inclusive) using Insertion Sort."""
    for i in range(start + 1, end + 1):
        key = nums[i]
        j = i - 1
        while j >= start and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = key

def merge_sort_by_indices(nums: list[int], start_index: int, end_index: int) -> list[int]:
    length = end_index - start_index + 1
    # Optimization: Use Insertion Sort for small subarrays to avoid recursion overhead
    if length <= 10:
        insertion_sort_range(nums, start_index, end_index)
        return nums
    
    midpoint = (start_index + end_index) // 2
    
    left_sorted = merge_sort_by_indices(nums, start_index, midpoint)
    
    right_sorted = merge_sort_by_indices(nums, midpoint + 1, end_index)
    
    return merge_by_indices(nums, start_index, midpoint, midpoint + 1, end_index)
    


def merge(first:list[int], second:list[int]) -> list[int]:
    len1 = len(first)
    len2 = len(second)
    left_index = 0
    right_index = 0
    merged = []
    while left_index < len1 and right_index < len2:
        if first[left_index] < second[right_index]:
            merged.append(first[left_index])
            left_index += 1
        elif first[left_index] >= second[right_index]:
            merged.append(second[right_index])
            right_index += 1
            
    if left_index < len1:
        merged.extend(first[left_index:])
    if right_index < len2:
        merged.extend(second[right_index:])
 
    return merged

def merge_sort(nums: list[int]) -> list[int]:
    
    if len(nums) <= 1:
        return nums
    
    midpoint = len(nums) // 2
    
    left_sorted = merge_sort(nums[:midpoint])
    right_sorted = merge_sort(nums[midpoint:])
    
    return merge(left_sorted, right_sorted)


def t1():
    N = 50
    nums = list(range(N + 1))
    
    shuffled_nums = fisher_yates_shuffle(nums)
    print(f"shuffled: {shuffled_nums}")
    sorted_nums = merge_sort(shuffled_nums)
    print(f"  sorted: {sorted_nums}")
    print(f"  is sorted: {verify_is_sorted(sorted_nums)}")
    
    print(f"\nafter sort, shuffled nums is : {shuffled_nums}")
    
    
    shuffled_nums2 = fisher_yates_shuffle(list(range(50 + 1)))
    
    
    print(f"    {shuffled_nums2=}")
    sorted_nums2 = merge_sort_by_indices(shuffled_nums2,0, len(shuffled_nums2) - 1)
    print(f"sorted by indices: {sorted_nums2}")
    print(f"  is sorted: {verify_is_sorted(sorted_nums2)}")


def main():
    t1()


if __name__ == '__main__':
    main()
    
    