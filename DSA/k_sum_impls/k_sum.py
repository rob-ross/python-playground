import math

import random


def k_sum_brute_force(N: int, target:int, max_k:int):
    if max_k <= 0:
        raise ValueError("max_k must be positive")
    if N < max_k:
        raise ValueError("N must be greater than or equal to max_k")
    if max_k > 4:
        raise ValueError("max_k limited to 4 or less")
    if max_k == 1:
        return [(target,)]

ResultList = list[ list[int] ]  #  typedef

def two_sum(nums:list[int], target: int) -> ResultList:
    """Return indices of the two numbers such that they add up to target_sum.
    Implemented using two pointers
    
    Args:
        nums (list[int]): Sorted list of integers.
        target (int): Target sum.
    
    Returns:
        tuple[int, int]: Indices of the two numbers that add up to target_sum.
    """
    left: int = 0
    right: int = len(nums) - 1
    result: ResultList = []
    while left < right:
        sum = nums[left] + nums[right]
        if sum == target:
            result.append( [left, right] )
            left  += 1
            right -= 1
        elif  sum < target:
            left += 1
        else:
            right -= 1
    return result

def three_sum(nums: list[int], target: int) -> ResultList:
    """Find all unique triplets that sum to the target_sum."""
    nums.sort()
    result: ResultList = []
    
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

k_sum_memo = {}
two_sum_memo = {}
def k_sum(nums: list[int], target_sum: int, k: int, find_one=True) -> ResultList:
    """Find k-tuples in nums that sum to target_sum. Assumes that nums is sorted in ascending order.  
    
    If find_one is False, this method exhaustively searches for all possible solutions. 
    Warning: this runs in O(N^k),where N is len(nums)
    If find_one == True ( the default), this method exits as soon as the first solution is found. 
    This has best case Omega(k).
    Note that even if find_one is True, if no solutions exist this method runs in O(N^(k-1)) time.   
    
    A nums element is not included more than once in any solution k-tuple. 
    If there are multiple elements in nums with the same value, that value is only added once to a solution tuple.
    Duplicate numbers are not included more than once in any solution k-tuple.
    
    If nums includes 0, it will be added to every solution tuple, as it is the additive identity.
    
    This method currently preempts exhaustive search for k > 7  when find_one is False. 
    
    Args:
        :param nums: A sorted list of ints. 
        :param target_sum: Desired sum for the k-tuples each chosen from nums list
        :param k: How many numbers to choose from nums list. This method currently preempts exhaustive search for k > 7
            when find_one is False. 
        :param find_one: (bool) If True, return as soon as a valid tuple is found. Default is True. If False, exhaustively
            searches for all possible solutions. Warning: this runs in O(N^k),where N is len(nums)
    Returns:
        ResultList: List of k-tuples that sum to target_sum. List will be empty if no solutions are found. List will
        contain the first k-tuple solution found if find_one is True, or all k-tuple solutions if find_one is False.
    """
    global k_sum_memo
    global two_sum_memo
    k_sum_memo = {}
    two_sum_memo = {}
    if k <= 0:
        raise ValueError(f"k must be positive, got {k=}")
    if len(nums) < k:
        raise ValueError("len(nums) must be greater than or equal to k")
    # if find_one == False and k > 7:
    #     raise ValueError("Finding all solutions when k > 7 is not feasible.")
    elif k > 900:
        raise ValueError(f"k cannot be larger than 900 so as not to exceed recursion depth, got {k=}")
    
    if k == 1:
        try:
            return [ [nums.index(target_sum)] ]
        except ValueError:
            return []
    
    return _k_sum_impl(nums, target_sum, k, 0, len(nums), find_one)


def _k_sum_impl(nums: list[int], target_sum: int, k:int, left_bound:int, right_bound:int , find_one=True) -> ResultList:
    """
    :param left_bound : the inclusive left bound of the window
    :param right_bound : the exclusive right bound of the window
    :rtype: ResultList
    """
    global k_sum_memo
    state = (target_sum, k, left_bound, right_bound)
    if state in k_sum_memo:
        return k_sum_memo[state]
    
    # 1. Pruning: Too heavy (Smallest possible sum > target)
    # If the k smallest numbers in our window are already too big, stop.
    if sum(nums[left_bound : left_bound + k]) > target_sum:
        k_sum_memo[state] = []
        return []
    
    # 2. Pruning: Too light (Largest possible sum < target)
    # If the k largest numbers in our window can't even reach the target, stop.
    if sum(nums[right_bound - k : right_bound]) < target_sum:
        k_sum_memo[state] = []
        return []    
       
    if k <= 2:
        # The base case.
        res = _two_sum_impl(nums, target_sum, left_bound, right_bound, find_one)
        k_sum_memo[state] = res
        return res
        
    result: ResultList= []
    k_sum_memo[state] = result
    
    for i in range(left_bound, right_bound - (k - 1)):
        # we subtract (k-1) from right_bound because we need to leave at least that many numbers at the end_index of the array
        # for any possible solution to succeed. 
        if nums[i] * k > target_sum: 
            break  # everything after nums[i] is too big
        
        # Optimization: if this number is the same as the last one, skip it
        # to avoid duplicate triplets in the result
        if i > 0 and nums[i] == nums[i-1]:
            continue
        
        # The new 'mini-target_sum' for our two-pointer search
        partial_target = target_sum - nums[i]
        
        # We only search the part of the list to the RIGHT of our current number
        left_index = i + 1
        right_index = right_bound  # exclusive bound
        
        indices_list = _k_sum_impl(nums, partial_target, k-1, left_index, right_index, find_one)
        for indices in indices_list:
            result.append( [i] + indices)
            if find_one:
                return result
    
    return result



def _two_sum_impl(nums:list[int], target_sum: int, left_bound: int, right_bound: int, find_one=True) -> ResultList:
    """Return indices of the two numbers such that they add up to target_sum.
    Runs in O(N), where N is len(nums).
    Implemented using two pointers.
    Args:
        :param nums: (list[int]) Sorted list of integers.
        :param target_sum: (int) Target sum.
        :param left_bound :  The inclusive left bound of the window
        :param right_bound : the exclusive right bound of the window
    
    Returns:
        list[ list[int, int] ]: Indices of the two numbers that add up to target_sum.
    """
    # global two_sum_memo
    # state = (target_sum, left_bound, right_bound)
    # if state in two_sum_memo:
    #     return two_sum_memo[state]
    
    left: int = left_bound
    right: int = right_bound - 1
    result: ResultList = []
    while left < right:
        sum_ = nums[left] + nums[right]
        if sum_ == target_sum:
            result.append( [left, right] )
            if find_one:
                # two_sum_memo[state] = result        
                return result
            left  += 1
            right -= 1
        elif  sum_ < target_sum:
            left += 1
        else:
            right -= 1
    
    # two_sum_memo[state] = result
    return result
    

def verify_result(result: ResultList, nums: list[ int ] , target: int):
    """Verify that every tuple in result sums exactly to target_sum. Verifies that no duplicates in any tuple.
    Prints error message to console if validation fails.
    """
    for t in result:
        values = [ nums[i] for i in t ]
        if sum(values) != target:
            print(f"Verification failed: indices {t} =  {values} do not sum to {target}")
            
            

def t_1():
    print(f"\nTesting k=2")
    target_sum = 11
    nums: list[ int ] = sorted( range(0, 101)) 
    result = two_sum(nums, target_sum)
    display_list = list(map(lambda t: tuple( nums[v] for v in t ), result))
    display_list.sort()
    print(f"two_sum: {len(display_list)=}, {display_list=}" )
    
    result = k_sum(nums, target_sum, 2, False)
    display_list = list(map(lambda t: tuple( nums[v] for v in t ), result))
    display_list.sort()
    print(f"k_sum(2):{len(display_list)=}, {display_list=}" )
    

def t_3():
    print(f"\nTesting k=3")    
    # nums = list(range(1, 26))
    # target_sum = 15
    nums = list(range(1, 101))
    target_sum = 85
    k = 3
    result = three_sum(nums, target_sum)
    verify_result(result, nums, target_sum)
    display_list = list(map(lambda t: tuple( nums[v] for v in t ), result))
    display_list.sort()
    print(f"three_sum: {len(display_list)=}, {display_list=}" )
    
    result = k_sum(nums, target_sum, k, find_one=False)
    verify_result(result, nums, target_sum)
    display_list = list(map(lambda t: tuple( nums[v] for v in t ), result))
    display_list.sort()
    print(f"k_sum(3):  {len(display_list)=}, {display_list=}" )    
    

def t_4():
    nums = list(range(1, 101))
    target_sum = 85
    k = 8  # len(nums)=100, len(display_list)=27493, k=8, target_sum=85 
    #k = 6
    result = k_sum(nums, target_sum, k, find_one=False)
    verify_result(result, nums, target_sum)
    display_result(nums, target_sum, k, result)
    
    print(f"{len(two_sum_memo)=}")

def t_5():
    """Simple test of searching for a target sum, iterating k from 1 to some number"""
    nums = list(range(1, 1001))
    target_sum = 5000
    find_one = True
    for k in range(2, 101):
        result = k_sum(nums, target_sum, k, find_one=find_one)
        verify_result(result, nums, target_sum)
        display_list = list(map(lambda t: tuple( nums[v] for v in t ), result))
        display_list.sort()
        # print(f"{len(display_list)=}, {display_list=}" )
        if find_one:
            print(f"{len(nums)=}, {len(display_list)=}, {k=}, {target_sum=}, {display_list=}" )
        else:
            print(f"{len(nums)=}, {len(display_list)=}, {k=}, {target_sum=}" )

def t_6():
    print(f"T 6 Count")
    max_k = 2  # we iterate from 1 to max_k
    start = 1; end = 10
    nums = sorted([1, 3, 5] +[i * 2 for i in range(start, end + 1)])
    
    target_sum = 11
    # target_sum = 8
    
    print(f"{len(nums)=}, {target_sum=} : {nums}")
    
    k = 3
    result = k_sum(nums, target_sum, k, find_one=False )
    display_result(nums, target_sum, k, result)

def display_result(nums: list[int], target_sum: int, k: int, result: ResultList):
    #  just display the first solution
    first_solution = [ result[0] ] if len(result) > 0 else []
    # display_list = list(map(lambda t: tuple( nums[v] for v in t ), first_solution))
    display_list = list(map(lambda t: tuple( nums[v] for v in t ), result))

    display_list.sort()
    print(f" {k=}, # solutions: {len(result)}, {target_sum=:<4} first solution: {display_list}" )

def t_mean_test():
    """Performance test. Measure execution for increasing values of k. 
    Generates mean test data that will only find a solution at the last steps of the algorithm. 
    Guarantees full O(N^(k-1)) time complexity. This will be MUCH slower than your current random tests!
    """
    print(f"Mean Test:")
    max_k = 900  # we iterate from 1 to max_k
    sample_size = max_k * 2  # ensures there are enough numbers to find a solution for any k
    start = 1; end = max_k * 10 # ensures sample range is large enough to accommodate and k with adequate sample variety
    sample_range = range(start, end + 1)
    
    nums = sorted(random.sample(sample_range, sample_size))
    print(f"{len(nums)=}, {nums=}")
    
    for k in range(1, max_k + 1):
        # Construct a target sum guaranteed to exist in the set
        # Force the algorithm to check the very last possible combination
        target_sum = sum(nums[-k:])
        result = k_sum(nums, target_sum, k)
        display_result(nums, target_sum, k, result)    

def t_meaner_test():
    print(f"Meaner Test:")
    max_k = 40  # we iterate from 1 to max_k
    start = 1; end = max_k * 10 # ensures sample range is large enough to accommodate and k with adequate sample variety
    nums = [i * 2 for i in range(start, end)]
    target_sum = 1001


    print(f"{len(nums)=}, last {max_k + 1} nums: {nums[-(max_k + 1):]}")
    
    for k in range(1, max_k + 1):
        result = k_sum(nums, target_sum, k, find_one=True)
        display_result(nums, target_sum, k, result)


def fiery_frumpy_fox_test():
    print(f"Fiery Frump Fox Test:")
    # n = 50
    # # k = (n - 1) // 2
    # evens = [2 * x for x in range(n + 1)]
    # nums = [1] + evens
    # target_sum = sum(evens[::2])
    
    max_k = 20
    for k in range(1, max_k + 1):
        n = 2 * k + 1
        evens = [2 * x for x in range(1, n + 1)]
        nums = [1] + evens
        target_sum = sum(evens[::2])
    
        print(f"{len(nums)=}, {k=}, last {max_k + 1} nums: {nums[-(max_k + 1):]}\n   ", end="")
    
        result = k_sum(nums, target_sum, k, find_one=True)
        display_result(nums, target_sum, k, result)

def t_super_increasing():
    print(f"Super Increasing Test:")
    max_k = 20  # we iterate from 1 to max_k
    for k in range(1, max_k + 1):
        nums = [ 2 ** i for i in range(1, 2*k + 1)]
        left = len(nums) // 2 - k //2
        # Construct a target sum guaranteed to exist in the middle of the set
        target_sum = sum(nums[left:left+k])
        # print(f"{len(nums)=}, last 10 nums: {nums[-10:]}...")
        result = k_sum(nums, target_sum, k, find_one=False)
        display_result(nums, target_sum, k, result)

def t_super_increasing_with_sprinkles():
    print(f"Super Increasing With Sprinkles Test:")
    max_k = 17  # we iterate from 1 to max_k
    for k in range(1, max_k + 1):
        nums = [ (k + 1)  ** i for i in range(1, k + 1)]
        left = len(nums) // 2 - k //2
        # Construct a target sum guaranteed to exist in the middle of the set
        target_sum = sum(nums[left:left+k])
        # sprinkle in some values in between
        nums.extend([ (k + 1 )  ** i + 1 for i in range(1, k + 1)])
        # nums.extend([ (k + 1 )  ** i + 2 for i in range(1, k + 1)])
        nums.sort()
        print(f"{len(nums)=}, last 10 nums: {nums[-10:]}...")
        result = k_sum(nums, target_sum, k, find_one=True)
        display_result(nums, target_sum, k, result)   

    print(f"{len(k_sum_memo)=}")        

def t_friendly_test():
    """Performance test. Measure execution for increasing values of k. Generates friendly test data guaranteed to
    find a solution in best-case time. """
    print(f"Friendly Test:")
    max_k = 900  # we iterate from 1 to max_k
    sample_size = max_k * 2  # ensures there are enough numbers to find a solution for any k
    start = 1; end = max_k * 10 # ensures sample range is large enough to accommodate and k with adequate sample variety
    sample_range = range(start, end + 1)
    
    nums = sorted(random.sample(sample_range, sample_size))
    print(f"{len(nums)=}, {nums=}")
    
    for k in range(1, max_k + 1):        
        # Construct a target sum guaranteed to exist in the set
        sample = random.sample(nums,k)
        target_sum = sum(sample)
        result = k_sum(nums, target_sum, k)
        display_result(nums, target_sum, k, result)
     

def main():
    # t_1()
    # t_3()
    # t_4()
    # t_5()
    t_6()
    # t_friendly_test()
    # t_mean_test()
    # t_meaner_test()
    # fiery_frumpy_fox_test()
    # t_super_increasing()
    # t_super_increasing_with_sprinkles()
    
if __name__ == '__main__':
    main()