"""k_sum dynamic programming implementation"""
from typing import Counter

""" 
Classification of computer science problems:
1. The Decision Problem: Can we sum to X? (Yes/No).
2. The Search Problem: Which items sum to X? (Find one).
3. The Counting Problem: How many ways can we sum to X? (Total count).
4. The Enumeration Problem: List every way to sum to X. (Show all).

Dynamic programming is most useful in decision and counting problems. 

"""
ResultList = list[ list[int] ]  #  typedef


def k_sum_search(nums: list[int], target_sum: int, k:int) -> list[int] :
    """Returns a tuple of size k that sum to target_sum, or an empty tuple. 
    """
    # We start_index with 1 way to make a sum of 0 using 0 items.
    # Key: (running_sum, items_count), Value: the number 'n' that reached this state
    
    possible_states: dict[tuple[int, int], int | None] = { (0, 0): None }
    
    for n in nums:
        new_states: dict[ tuple[int,int], int]  = {}
        for (running_sum, items_count), number_added in possible_states.items():
            # If we add the current number "n" to current state:
            next_sum   = running_sum + n
            next_count = items_count + 1
            if next_sum <= target_sum and next_count <= k:
                if (next_sum, next_count) not in possible_states:
                    new_states[(next_sum, next_count)] = n
            
        possible_states.update(new_states)
        
        # Check if we hit the target after updating states for this number 'n'
        if (target_sum, k) in possible_states:
            # Backtrack to find the path
            results = []
            curr_sum, curr_k = target_sum, k
            while curr_k > 0:
                number_used = possible_states[(curr_sum, curr_k)]
                results.append(number_used)
                curr_sum -= number_used
                curr_k -= 1
            return results
                
    return []

def k_sum_counting(nums: list[int], target_sum: int, k:int) -> int:
    """Returns the number of unique combinations of size k that sum to target_sum.
    """
    # Key: (running_sum, items_count), Value: number of ways to reach it
    # We start_index with 1 way to make a sum of 0 using 0 items.
    state_counts = Counter({ (0,0): 1 })
    for n in nums:
        new_counts = Counter()
        for (current_sum, current_count), ways in state_counts.items():
            # If we add the current number "n" to current state:
            next_sum   = current_sum + n
            next_count = current_count + 1
            
            if next_sum <= target_sum and next_count <= k:
                # If we could reach the 'current' state in 'ways' ways,
                # we can now reach the 'next' state in those same 'ways' ways.
                new_counts[(next_sum, next_count)] += ways
        
        # Add all new ways found into our main tracker
        state_counts.update(new_counts)
    
    return state_counts[(target_sum, k)]    

def k_sum_decision(nums: list[int], target_sum: int, k: int) -> bool:
    """
    Returns True if any subset of size k sums exactly to target_sum.
    This is the Decision Problem solved using Tabulation (Bottom-Up DP).
    
    Max States in possible_states  = (target_sum + 1) * (k + 1)
    
    Early on (Small n): It behaves like O(2^n) because everything is new.
    Later on (Large n): It transitions to Pseudo-Polynomial time: O(n * k * target_sum).
    
    When is this better/worse than the two-pointer approach?
        Recursive Two-Pointer (O(n^(k-1))): 
            This is great when k is small (like k=2 or k=3) and n is large. It doesn't care if the target is 10 or 10,000,000.
        Dynamic Programming (O(n * k * T)): 
            This is great when the target_sum is small. If you are looking for a sum of 100 using 50 numbers out of 1,000,
            DP will crush the recursive version because 1000 * 50 * 100 is much smaller than 1000 to the power of 49.    
    """
    # Key: (running_sum, items_count)
    # We start_index knowing we can make a sum of 0 using 0 items.
    possible_states = {(0, 0)}

    for n in nums:
        new_states = set()
        for current_sum, current_count in possible_states:
            # If we add the current number "n" to current state:
            next_sum   = current_sum + n
            next_count = current_count + 1
            
            if target_sum == next_sum and k == next_count:
                # Target Hit.
                return True
            
            # Pruning: Only track states that are still useful
            if next_sum <= target_sum and next_count <= k:
                new_states.add((next_sum, next_count))
        
        # Merge the new possibilities into our map
        possible_states.update(new_states)
        
    # print(f"possible_states: {len(possible_states)} : {sorted(possible_states)}")

    return (target_sum, k) in possible_states

def display_decision_result(nums: list[int], target_sum: int, k: int, solution_exists: bool):
    print(f" {k=}, {target_sum=:<4}, solution?: {solution_exists}  {nums[-10:]=}... ")

def display_count_result(nums: list[int], target_sum: int, k: int, solution_count   : int):
    print(f" {k=}, {target_sum=:<4}, #solutions: {solution_count}  {nums[-10:]=}... ")

def display_result(nums: list[int], target_sum: int, k: int, result: ResultList):
    print(f" {k=}, # solutions: {len(result)}, {target_sum=:<4} solution: {result}" )
    
def t_1():
    print(f"T 1")
    max_k = 2  # we iterate from 1 to max_k
    start = 1; end = 3
    nums = [i * 2 for i in range(start, end + 1)]
    
    target_sum = 11

    print(f"{len(nums)=}, {target_sum=} : {nums}")

    k = 2
    solution_exists = k_sum_decision(nums, target_sum, k )    
    display_decision_result(nums, target_sum, k, solution_exists)
    
def t_1_count():
    print(f"T 1 Count")
    max_k = 2  # we iterate from 1 to max_k
    start = 1; end = 10
    nums = sorted([1, 3, 5] +[i * 2 for i in range(start, end + 1)])
    
    target_sum = 11
    
    print(f"{len(nums)=}, {target_sum=} : {nums}")
    
    k = 3
    solution_count = k_sum_counting(nums, target_sum, k )
    display_count_result(nums, target_sum, k, solution_count)    

def t_1_search():
    print(f"T 1 Search")
    max_k = 2  # we iterate from 1 to max_k
    start = 1; end = 10
    nums = sorted([1, 3, 5] +[i * 2 for i in range(start, end + 1)])
    
    target_sum = 11
    
    print(f"{len(nums)=}, {target_sum=} : {nums}")
    
    k = 3
    solution = k_sum_search(nums, target_sum, k )
    display_result(nums, target_sum, k, [solution])


def t_even_odd():
    print(f"Test: All even values, odd target:")
    max_k = 40  # we iterate from 1 to max_k
    start = 1; end = max_k * 10 # ensures sample range is large enough to accommodate and k with adequate sample variety
    nums = [i * 2 for i in range(start, end)]
    target_sum = 1001
        
    print(f"{len(nums)=}, last {max_k + 1} nums: {nums[-(max_k + 1):]}")
    
    for k in range(1, max_k + 1):
        solution_exists = k_sum_decision(nums, target_sum, k )
        display_decision_result(nums, target_sum, k, solution_exists)


def main():
    # t_even_odd()
    # t_1()
    # t_1_count()
    t_1_search()

if __name__ == '__main__':
    main()        