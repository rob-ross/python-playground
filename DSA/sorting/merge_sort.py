from DSA.sorting.shuffle import fisher_yates_shuffle, verify_is_sorted


def _merge_by_indices(nums: list[int], buffer: list[int], left_start: int, left_end: int, right_start:int, right_end: int) -> list[int]:
    """ Merge the sublists bounded by the argument indices. Merges to buffer."""
    left_index = left_start
    right_index = right_start
    k = 0
        
    while left_index <= left_end and right_index <= right_end:
        if nums[left_index] <= nums[right_index]:
            buffer[k] = nums[left_index]
            left_index += 1
        else:
            buffer[k] = nums[right_index]
            right_index += 1
        k += 1
    
    if left_index <= left_end:
        remaining = left_end - left_index + 1
        buffer[k : k + remaining] = nums[left_index : left_end + 1]
        k += remaining
        
    if right_index <= right_end:
        remaining = right_end - right_index + 1
        buffer[k : k + remaining] = nums[right_index : right_end + 1]
        k += remaining
        
    nums[left_start : right_end + 1] = buffer[:k]
        
    return nums

def _insertion_sort_range(nums: list[int], start: int, end: int) -> None:
    """Sorts the sublist defined by start and end (inclusive) using Insertion Sort."""
    for i in range(start + 1, end + 1):
        key = nums[i]
        j = i - 1
        while j >= start and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = key

def _merge_sort_by_indices(nums: list[int], buffer: list[int], start_index: int, end_index: int) -> list[int]:
    length = end_index - start_index + 1
    # Optimization: Use Insertion Sort for small subarrays to avoid recursion overhead
    if length <= 10:
        _insertion_sort_range(nums, start_index, end_index)
        return nums
    
    midpoint = (start_index + end_index) // 2
    
    left_sorted = _merge_sort_by_indices(nums, buffer, start_index, midpoint)
    
    right_sorted = _merge_sort_by_indices(nums, buffer, midpoint + 1, end_index)
    
    return _merge_by_indices(nums, buffer, start_index, midpoint, midpoint + 1, end_index)

def merge_sort(nums: list[int]) -> list[int]:
    """worst/average/best: Theta(n log n) time, Theta(n) space """
    length = len(nums)
    buffer: list[int] = [0] * length
    return _merge_sort_by_indices(nums, buffer,0, length - 1)


def merge_slices(first:list[int], second:list[int]) -> list[int]:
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

def merge_sort_slices(nums: list[int]) -> list[int]:
    
    if len(nums) <= 1:
        return nums
    
    midpoint = len(nums) // 2
    
    left_sorted = merge_sort_slices(nums[:midpoint])
    right_sorted = merge_sort_slices(nums[midpoint:])
    
    return merge_slices(left_sorted, right_sorted)


def t1():
    N = 50
    nums = list(range(N + 1))
    
    shuffled_nums = fisher_yates_shuffle(nums)
    print(f"shuffled: {shuffled_nums}")
    sorted_nums = merge_sort_slices(shuffled_nums)
    print(f"  sorted: {sorted_nums}")
    print(f"  is sorted: {verify_is_sorted(sorted_nums)}")
    
    print(f"\nafter sort, shuffled nums is : {shuffled_nums}")
    
    
    shuffled_nums2 = fisher_yates_shuffle(list(range(50 + 1)))
    
    
    print(f"    {shuffled_nums2=}")
    sorted_nums2 = merge_sort(shuffled_nums2)
    print(f"sorted by indices: {sorted_nums2}")
    print(f"  is sorted: {verify_is_sorted(sorted_nums2)}")


def main():
    t1()


if __name__ == '__main__':
    main()
    
    