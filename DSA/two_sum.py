


def two_sum__two_pointers(nums:list[int], target: int) -> tuple[int, int] | tuple[None, None]:
    """Return indices of the two numbers such that they add up to target.
    Implemented using two pointers
    
    Args:
        nums (list[int]): List of integers.
        target (int): Target sum.
    
    Returns:
        tuple[int, int]: Indices of the two numbers that add up to target.
    """
    nums = sorted(nums)  # need to ensure this 
    left: int = 0
    right: int = len(nums) - 1
    result = (None, None)
    while left < right:
        sum = nums[left] + nums[right]
        if sum == target:
            return left, right
        elif  sum < target:
            left += 1
        else:
            right -= 1    
    return result   
 
def t_two_sum__two_pointers():    
    nums = [ ( [2,7,11,15],  9, (0,1) ),
             ( [2,7,11,15], 13, (0,2) ),
             ( [2,7,11,15], 18, (1,2) ),
             ( [2,7,11,15], 22, (1,3) ) ,             
    ]
    for nums, target, expected in nums:        
        result = two_sum__two_pointers(nums, target)
        assert result == expected, f"Expected {expected} but got {result}"
        print(f"Test passed: {result} == {expected}")


def main():
    t_two_sum__two_pointers()


if __name__ == '__main__':
    main()