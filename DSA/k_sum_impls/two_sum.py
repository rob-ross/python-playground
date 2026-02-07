"""Various implementations of two_sum algorithm."""
from collections import defaultdict

from random import shuffle
from itertools import repeat, combinations, product

"""
Classification of computer science problems:
1. The Decision Problem: Can we sum to X? (Yes/No).
2. The Counting Problem: How many ways can we sum to X? (Total count).
3. The Search Problem: Which items sum to X? (Find one).
4. The Enumeration Problem: List every way to sum to X. (Show all).
"""

# todo Implement custom methods for when there are no duplicates in the list

ResultList = list[ tuple[int,int] ]  #  typedef


####################################################################
# UNSORTED IMPLS
####################################################################

def two_sum_decision_unsorted(nums: list[int], target_sum: int, ignore_duplicates=True) -> bool:
    """Return True if there are two items in the argument list that sum to target_sum, otherwise returns False. 
    `nums` can be unsorted.  Duplicates are not allowed
    Worst case time O(N), space O(N)  
    """
    seen = set()
    if ignore_duplicates:
        for n in nums:
            if n in seen:
                continue
            complement = target_sum - n
            if complement in seen:
                return True
            seen.add(n)                              
    else:            
        for n in nums:
            complement = target_sum - n
            if complement in seen:
                return True
            seen.add(n)
                
    return False

def two_sum_count_unsorted(nums: list[int], target_sum: int, ignore_duplicates=True) -> int:
    """Return the number of disjoint pairs that sum to target_sum if ignore_duplicates is True, or
    return the total number of pairs that sum to target_sum if ignore_duplicates is False.
    `nums` can be unsorted. 
    
    Worst case: Time: O(N), Space: O(N).
    """
    count = 0
    if ignore_duplicates:
        seen = set()
        for n in nums:
            if n in seen: # If we have already processed this number, skip.
                continue
            complement = target_sum - n
            if complement in seen:
                count +=1
            seen.add(n) # Add the number to seen so we don't process it again.
    else:
        freq: dict[int, int] = {}
        for n in nums:
            complement = target_sum - n
            count += freq.get(complement, 0)
            freq[n] = freq.get(n, 0) + 1
    
    return count

def two_sum_search_values_unsorted(nums: list[int], target_sum: int, ignore_duplicates=True) -> tuple[int,int] | None:
    """Return a tuple of the values of two items from the argument list that sum to target_sum. If there is no solution,
    return None.
    `nums` can be unsorted.
    Worst case time O(N), space O(N)  
    """
    seen = set()
    if ignore_duplicates:
        for n in nums:
            complement = target_sum - n            
            if complement == n:
                continue  # skip duplicate                        
            if complement in seen:
                return complement, n
            seen.add(n)
    else:
        for n in nums:
            complement = target_sum - n
            if complement in seen:
                return complement, n
            seen.add(n)
    
    return None

def two_sum_search_indices_unsorted(nums: list[int], target_sum: int, ignore_duplicates=True) -> tuple[int, int] | None:
    """Return a tuple of the indices of two items from the argument list that sum to target_sum. If there is no solution,
    return None.
    `nums` can be unsorted.
    Worst case time O(N), space O(N)  
    """
    seen: dict[int,int] = {}  # maps a value to its index
    
    if ignore_duplicates:
        for i, n in enumerate(nums):
            complement = target_sum - n
            if complement != n and complement in seen:
                return seen[complement], i
            seen[n] = i
    else:      
        for i, n in enumerate(nums):
            complement = target_sum - n
            if complement in seen:
                return seen[complement], i
            seen[n] = i
        
    return None

def two_sum_enumerate_values_unsorted(nums: list[int], target_sum: int, ignore_duplicates=True) -> ResultList:
    """Return a list of all 2-item tuples from the argument list that sum to target_sum. If there is no solution,
    return an empty list.
    `nums` can be unsorted.
    Worst case time O(N) if ignore_duplicates is True, else O(N^2). Space O(N).
    """
    result: ResultList = []
    
    if ignore_duplicates:
        seen = set()
        for n in nums:
            if n in seen:
                continue
            complement = target_sum - n
            if complement in seen:
                result.append( (complement, n) )
            seen.add(n)
    else:
        freq: dict[int, int] = defaultdict(int)
        for n in nums:
            complement = target_sum - n
            result.extend(repeat((complement, n), freq[complement]))
            freq[n] += 1
    
    return result

def two_sum_enumerate_indices_unsorted(nums: list[int], target_sum: int, ignore_duplicates=True) -> ResultList:
    """Return a list of all 2-item tuples of indices from the argument list that sum to target_sum. 
    If there is no solution, return an empty list.
    `nums` can be unsorted.
    Worst case time O(N) if ignore_duplicates is True, else O(N^2). Space O(N).
    """
    result: ResultList = []
    if ignore_duplicates:
        seen: dict[int,int] = {}  # maps n to an index
        for i, n in enumerate(nums):
            if n in seen:
                continue  # skip duplicate
            complement = target_sum - n
            if complement in seen:
                result.append(( seen[complement], i))
            seen[n] = i
    else:
        seen: dict[int, list[int]] = defaultdict(list)  # maps n to a list of indices
        for i, n in enumerate(nums):
            complement = target_sum - n
            if complement in seen:
                result.extend( (index, i) for index in seen[complement] )
            seen[n].append(i)
        
    return result

    
    

####################################################################
# SORTED IMPLS
####################################################################


def two_sum_decision_sorted(nums:list[int], target_sum: int, ignore_duplicates=True) -> bool:
    """Returns True if there are two items in the argument list that sum to target_sum, otherwise returns False. 
    `nums` must be sorted.
    Worst case time O(N), space O(1)  
    """
    length: int = len(nums)
    left:   int = 0
    right:  int = length - 1
    if ignore_duplicates:
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                if nums[left] != nums[right]:
                    return True                    
                break  # only duplicates are left, no more items to process 
            elif  sum < target_sum:
                left += 1
                while left < right and nums[left + 1] == nums[left]:  # skip duplicate
                    left +=1
            else:
                right -= 1
                while left < right and nums[right -1 ] == nums[right]:  # skip duplicate
                    right -= 1                
    else:
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                return True
            elif  sum < target_sum:
                left += 1
            else:
                right -= 1      
        
    return False

def two_sum_count_sorted(nums: list[int], target_sum: int, ignore_duplicates=True) -> int:
    """Return the number of disjoint pairs that sum to target_sum if ignore_duplicates is True, or
    return the total number of pairs that sum to target_sum if ignore_duplicates is False.
    `nums` must be sorted. 
    
    Worst case: Time: O(N), Space: O(1).
    """    
    length:int = len(nums)
    left:  int = 0
    right: int = length - 1
    count = 0
    if ignore_duplicates:
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                if nums[left] == nums[right]:
                    break  # only duplicates are left, no more items to process                    
                    
                if nums[left] != nums[right]:
                    count += 1
                    left  += 1
                    right -= 1
            elif sum < target_sum:
                left  += 1
            else:
                right -= 1     
                
            # skip duplicates
            while 0 < left < right and nums[left] == nums[left - 1]:
                left  += 1
            while left < right < length - 1 and nums[right] == nums[right + 1]:
                right -= 1            
    else:        
        while left < right:
            sum = nums[left] + nums[right]
            if sum < target_sum:
                left  += 1
            elif sum > target_sum:
                right -= 1
            else: 
                if nums[left] == nums[right]:
                    # the run of numbers between the pointers are the same. 
                    num_dupes = right - left + 1
                    count += num_dupes * (num_dupes - 1) // 2  # number of pairs 
                    break  # no more items to process
                    
                left_dupes  = 0
                right_dupes = 0 
                left_num = nums[left]
                right_num = nums[right]
                while nums[left] == left_num:
                    left_dupes += 1
                    left += 1
                
                while nums[right] == right_num:
                    right_dupes += 1
                    right -= 1
            
                count += left_dupes * right_dupes
                            
    return count

def two_sum_search_values_sorted(nums: list[int], target_sum: int, ignore_duplicates=True) -> tuple[int, int] | None:
    """Return a tuple of the values of two items from the argument list that sum to target_sum. If there is no solution,
    return None.
    `nums` must be sorted.
    Worst case time O(N), space O(1)  
    """    
    length = len(nums)
    left = 0
    right = length - 1
    
    if ignore_duplicates:
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                if nums[left] != nums[right]:
                    return nums[left], nums[right]
                break  # only duplicates left
            elif sum < target_sum:
                left += 1
            else:
                right -= 1            
    else:
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                return nums[left], nums[right]
            elif sum < target_sum:
                left += 1
            else:
                right -= 1

    return None

def two_sum_search_indices_sorted(nums: list[int], target_sum: int, ignore_duplicates=True) -> tuple[int, int] | None:
    """Return a tuple of the indices of two items from the argument list that sum to target_sum. If there is no solution,
    return None.
    `nums` must be sorted.
    Worst case time O(N), space O(1)  
    """
    left: int = 0
    right: int = len(nums) - 1
    length = len(nums)
    
    if ignore_duplicates:
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                if nums[left] != nums[right]:
                    return left, right
                break  # only duplicates left                              
            elif  sum < target_sum:
                left += 1
            else:
                right -= 1
    else:
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                return left, right
            elif  sum < target_sum:
                left += 1
            else:
                right -= 1
    
    
    return None

def two_sum_enumerate_values_sorted(nums:list[int], target_sum: int, ignore_duplicates=True) -> ResultList:
    """Return all pairs of items from the argument list that sum to target_sum. If there is no solution,
    return None. If ignore_duplicates is True, return only disjoint pairs.
    `nums` must be sorted.
    Worst case time O(N), space O(1)  
    """
    length = len(nums)
    left: int = 0
    right: int = length - 1
    result: ResultList = []
    
    if ignore_duplicates:
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                if nums[left] == nums[right]:
                    break  # only duplicates remain
                else:
                    result.append( (nums[left], nums[right]) )
                    left  += 1
                    right -= 1
            elif  sum < target_sum:
                left += 1
            else:
                right -= 1
            
            # skip duplicates
            while 0 < left < right and nums[left] == nums[left - 1]:
                left  += 1
            while left < right < length - 1 and nums[right] == nums[right + 1]:
                right -= 1
    
    else:
        while left < right:
            sum = nums[left] + nums[right]
            if  sum < target_sum:
                left += 1
            elif sum > target_sum:
                right -= 1
            else:
                left_num = nums[left]
                right_num = nums[right]
                if left_num == right_num:
                    # the run of numbers between the pointers are the same. 
                    num_dupes = right - left + 1
                    num_pairs = num_dupes * (num_dupes - 1) // 2
                    result.extend( repeat( ( left_num, right_num ), num_pairs) )
                    break  # no more items to process            
                    
                left_dupes  = 0
                right_dupes = 0

                while nums[left] == left_num:
                    left_dupes += 1
                    left += 1
                
                while nums[right] == right_num:
                    right_dupes += 1
                    right -= 1
                
                result.extend( repeat( ( left_num, right_num ), left_dupes * right_dupes) )
    
    return result

def two_sum_enumerate_indices_sorted(nums:list[int], target_sum: int, ignore_duplicates=True) -> ResultList:
    """Return all pairs of the indices of two items from the argument list that sum to target_sum. If there is no solution,
    return None. If ignore_duplicates is True, return only disjoint pairs.
    `nums` must be sorted.
    Worst case if ignore_duplicates is True: Time: O(N) Space: O(1). 
    Worst case if ignore_duplicates is False: Time: O(N^2) Space: O(N^2), 
    depending on the number of duplicates and target_sum
    """
    length = len(nums)
    left: int = 0
    right: int = length - 1
    result: ResultList = []
    
    if ignore_duplicates:
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                if nums[left] == nums[right]:
                    break  # only duplicates remain
                else:
                    result.append( (left, right) )
                    left  += 1
                    right -= 1
            elif  sum < target_sum:
                left += 1
            else:
                right -= 1
            
            # skip duplicates
            while 0 < left < right and nums[left] == nums[left - 1]:
                left  += 1
            while left < right < length - 1 and nums[right] == nums[right + 1]:
                right -= 1
    
    else:
        while left < right:
            sum = nums[left] + nums[right]
            if  sum < target_sum:
                left += 1
            elif sum > target_sum:
                right -= 1
            else:
                left_num = nums[left]
                right_num = nums[right]
                if left_num == right_num:
                    # the run of numbers between the pointers are the same. 
                    # We need all pairs of indices from this run: range(left, right + 1)
                    result.extend(combinations(range(left, right + 1), 2))                    
                    break  # no more items to process            
                
                left_dupes  = 0
                right_dupes = 0
                left_start = left
                while nums[left] == left_num:
                    left_dupes += 1
                    left += 1
                    
                right_end = right
                while nums[right] == right_num:
                    right_dupes += 1
                    right -= 1
                
                # The left run of indices is [left_start...left-1] and the right run is [right+1...right_end]
                result.extend(product(range(left_start, left), range(right + 1, right_end + 1)))
    
    return result


####################################################################
# NO DUPLICATES IMPL  assumes there are no duplicates in the list
####################################################################

def two_sum_decision_nodupes(nums:list[int], target_sum: int, is_sorted: bool = True) -> bool:
    
    if is_sorted:
        left = 0
        right = len(nums)
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                return True
            if sum < target_sum:
                left += 1
            else:
                right -= 1
    else:
        seen =  set()
        for n in nums:
            complement = target_sum - n
            if complement in seen:
                return True
            seen.add(n)
    
    return False
        
def two_sum_count_nodupes(nums:list[int], target_sum: int, is_sorted: bool = True) -> int:
    
    count = 0
    if is_sorted:
        left = 0
        right = len(nums)
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                count +=1
                left += 1
                right -= 1
            elif sum < target_sum:
                left += 1
            else:
                right -= 1                
    else:
        seen = set()
        for n in nums:
            complement =  target_sum - n
            if complement in seen:
                count += 1
            seen.add(n)
    
    return count

def two_sum_search_values_nodupes(nums:list[int], target_sum: int, is_sorted: bool = True) ->  tuple[int, int] | None :
    if is_sorted:
        left = 0
        right = len(nums)
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                return nums[left], nums[right]
            if sum < target_sum:
                left += 1
            else:
                right -= 1
    else:
        seen = set()
        for n in nums:
            complement = target_sum - n
            if complement in seen:
                return complement, n
            seen.add(n)
    
    return None

def two_sum_search_indices_nodupes(nums:list[int], target_sum: int, is_sorted: bool = True) -> tuple[int, int] | None :
    if is_sorted:
        left = 0
        right = len(nums)
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                return left, right
            if sum < target_sum:
                left += 1
            else:
                right -= 1
    else:
        seen: dict[int, int] = {}  # maps value to index
        for i, n in enumerate(nums):
            complement = target_sum - n
            if complement in seen:
                return seen[complement], i
            seen[n] = i
    
    return None





def two_sum_enumerate_values_nodupes(nums:list[int], target_sum: int, is_sorted: bool = True) -> ResultList :
    results: ResultList = []
    if is_sorted:
        left = 0
        right = len(nums)
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target_sum:
                results.append( (nums[left], nums[right]) )
            elif sum < target_sum:
                left += 1
            else:
                right -= 1
                
    else:
        seen = set()
        for n in nums:
            complement = target_sum - n
            if complement in seen:
                results.append( (complement, n) )
            seen.add(n)
    
    return results

def two_sum_enumerate_indices_nodupes(nums:list[int], target_sum: int, is_sorted: bool = True) -> ResultList :
    results: ResultList = []
    if is_sorted:
        left = 0
        right = len(nums)
        sum = nums[left] + nums[right]
        if sum == target_sum:
            results.append( (left, right) )
        elif sum < target_sum:
            left += 1
        else:
            right -= 1
    else:
        seen: dict[int, int] = {}  # maps value to index
        for i, n in enumerate(nums):
            complement = target_sum - n
            if complement in seen:
                results.append( (seen[complement], i) )
            seen[n] = i
    
    return results



# -------------------------------------------------------------------------------------------------------------------

def three_sum(nums: list[int], target: int) -> list[list[int]]:
    """Find all unique triplets that sum to the target_sum."""
    nums.sort()
    result: list[list[int]] = []
    
    for i in range(len(nums) - 2):
        # Optimization: if this number is the same as the last one, skip it
        # to avoid duplicate triplets in the result
        if i > 0 and nums[i] == nums[i-1]:
            continue
        
        # The new 'mini-target_sum' for our two-pointer search
        two_sum_target = target - nums[i]
        
        # We only search the part of the list to the RIGHT of our current number
        left = i + 1
        right = len(nums) - 1
        
        while left < right:
            current_sum = nums[left] + nums[right]
            if current_sum == two_sum_target:
                result.append( [i, left, right] )
                
                left += 1
                right -= 1
            elif current_sum < two_sum_target:
                left += 1
            else:
                right -= 1
    
    return result

def t_3():
    print(f"\nTesting k=3")
    # nums = list(range(1, 26))
    # target_sum = 15
    nums = list(range(1, 101))
    target_sum = 85
    k = 3
    result: list[list[int]] = three_sum(nums, target_sum)
    verify_result(result, nums, target_sum)
    display_list = list(map(lambda t: tuple( nums[v] for v in t ), result))
    display_list.sort()
    print(f"three_sum: {len(display_list)=}, {display_list=}" )
    
def verify_result(result: ResultList, nums: list[ int ] , target: int):
    """Verify that every tuple in result sums exactly to target_sum.
    Prints error message to console if validation fails.
    """
    for t in result:
        values = [ nums[i] for i in t ]
        if sum(values) != target:
            print(f"Verification failed: indices {t} =  {values} do not sum to {target}")
            
        
def t_unsorted_two_sum() -> None:
    nums = list(range(1,11)) # (1,6), (2,5), (3,4) are all solutions
    shuffle(nums)
    target_sum = 7
    
    decision: bool = two_sum_decision_unsorted(nums, target_sum)
    print(f"\ntwo_sum_decision_unsorted({nums}, {target_sum}) = {decision}")
    
    result = two_sum_search_indices_unsorted(nums, target_sum)
    print(f"two_sum_search_indices_unsorted({nums}, {target_sum}) = {result}")
    
    result = two_sum_search_values_unsorted(nums, target_sum)
    print(f"two_sum_search_values_unsorted( {nums}, {target_sum}) = {result}")
    
    result = two_sum_count_unsorted(nums, target_sum)
    print(f"two_sum_count_unsorted({nums}, {target_sum}) = {result}")
        
    result = two_sum_enumerate_indices_unsorted(nums, target_sum)
    print(f"two_sum_enumerate_indices_unsorted({nums}, {target_sum}) = {result}")
    
    result = two_sum_enumerate_values_unsorted(nums, target_sum)
    print(f"two_sum_enumerate_values_unsorted( {nums}, {target_sum}) = {result}")
    
    
    print("\nWith duplicates:")
    with_duplicates = nums + [2, 3]
    result = two_sum_count_unsorted(with_duplicates, target_sum, ignore_duplicates=True)
    print(f"two_sum_count_unsorted({with_duplicates}, {target_sum}, ignore_duplicates=True)  = {result}")
    
    result = two_sum_count_unsorted(with_duplicates , target_sum, ignore_duplicates=False)
    print(f"two_sum_count_unsorted({with_duplicates}, {target_sum}, ignore_duplicates=False) = {result}")    


def t_unsorted_two_sum_duplicates() -> None:
    num_source = list(range(1,11)) + [ 2 , 3]
    target_sum = 7
    
    num_source = [1,2,2,3,3,4]    
    target_sum = 5
    
    num_source = [2,2,3,3]
    target_sum = 5
    
    num_source = [2,2, 2]
    target_sum = 4 
        
    sorted_nums = sorted(num_source)  # add duplicates
    # (1,6), (2,5), (3,4) are all solutions
    shuffled_nums = sorted_nums[:]
    shuffle(shuffled_nums)
    
    
    # decision : sorted state, duplicates allowed, output: bool
    # count ; sorted state, duplicates allowed, output: int
    
    # search    : sorted state, indices vs values, duplicates allowed, output: ResultList    
    # enumerate : sorted state, indices vs values, duplicates allowed, output: ResultList
    
    """
    class TwoSumFunction
        function type - decision, count, search, enumerate
        base name : two_sum_decision, two_sum_count, two_sum_search, two_sum_enumerate
        return type: bool, int, ResultList
        arglist_is_sorted

        
        argument list is the same in all cases
    """
    
    function_map = {
        "two_sum_decision_sorted"           : two_sum_decision_sorted,
        "two_sum_decision_unsorted"         : two_sum_decision_unsorted,
        
        "two_sum_count_sorted"              : two_sum_count_sorted,
        "two_sum_count_unsorted"            : two_sum_count_unsorted,
        
        "two_sum_search_values_sorted"      : two_sum_search_values_sorted,
        "two_sum_search_values_unsorted"    : two_sum_search_values_unsorted,
        "two_sum_search_indices_sorted"     : two_sum_search_indices_sorted,
        "two_sum_search_indices_unsorted"   : two_sum_search_indices_unsorted,
        
        "two_sum_enumerate_values_sorted"   : two_sum_enumerate_values_sorted,
        "two_sum_enumerate_values_unsorted" : two_sum_enumerate_values_unsorted,
        "two_sum_enumerate_indices_sorted"  : two_sum_enumerate_indices_sorted,
        "two_sum_enumerate_indices_unsorted": two_sum_enumerate_indices_unsorted,
       
    }
    
    base_name = "two_sum"
    
    sort_kinds  = ["sorted", "unsorted"]
    result_kinds = ["values", "indices"]
    
    for suffix in sort_kinds:
        nums = sorted_nums if suffix == "sorted" else shuffled_nums
        func_name = "two_sum_decision_" + suffix
        for dupes in [True, False]:
            decision = function_map[func_name](nums, target_sum, dupes)
            print(f"{func_name}({nums}, {target_sum}, ignore_duplicates={dupes}) = {decision}")
    print()
    for suffix in sort_kinds:
        nums = sorted_nums if suffix == "sorted" else shuffled_nums
        func_name = "two_sum_count_" + suffix
        for dupes in [True, False]:
            count = function_map[func_name](nums, target_sum, dupes)
            print(f"{func_name}({nums}, {target_sum}, ignore_duplicates={dupes}) = {count}")
    print()
    for result_kind in result_kinds:
        for suffix in sort_kinds:           
            nums = sorted_nums if suffix == "sorted" else shuffled_nums    
            func_name = "two_sum_search_"+result_kind + "_" + suffix
            for dupes in [True, False]:
                results: ResultList = function_map[func_name](nums, target_sum, dupes)
                print(f"{func_name}({nums}, {target_sum}, ignore_duplicates={dupes}) = {results}")
    
    print()
    for result_kind in result_kinds:
        for suffix in sort_kinds:
            nums = sorted_nums if suffix == "sorted" else shuffled_nums
            func_name = "two_sum_enumerate_"+result_kind + "_" + suffix
            for dupes in [True, False]:
                results: ResultList = function_map[func_name](nums, target_sum, dupes)
                print(f"{func_name:35}({nums}, {target_sum}, ignore_duplicates={dupes!s:5}) = {results}")
                

def t_two_sum_decision_sorted():
    nums = list(range(10)) # (1,6), (2,5), (3,4) are all solutions    
    target = 7
    result = two_sum_decision_unsorted(nums, target)
    print(f"\ntwo_sum_decision_sorted({nums}, {target}) = {result}")    
    
def t_1():
    first = 1
    last = 100
    target_sum = 11
    print(f"\nTesting two_sum_enumeration_sorted() for range {first}-{last}, {target_sum=}")
    nums: list[ int ] = sorted( range(first, last + 1))
    result = two_sum_enumerate_indices_sorted(nums, target_sum)
    verify_result(result, nums, target_sum)
    # result contains the indices of solution tuples, must convert to values for dispay
    display_list = list(map(lambda t: tuple( nums[v] for v in t ), result))
    display_list.sort()
    print(f"two_sum: number solutions: {len(display_list)}, solutions: {display_list}" )


def main():
    # t_unsorted_two_sum    
    t_unsorted_two_sum_duplicates()
    # t_two_sum_decision_sorted()
    # t_1()


if __name__ == '__main__':
    main()