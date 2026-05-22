

"""

Given an integer array nums sorted in non-decreasing order, remove the duplicates in-place such that each unique element appears only once. The relative order of the elements should be kept the same.

Consider the number of unique elements in nums to be k. After removing duplicates, return the number of unique elements k.

The first k elements of nums should contain the unique numbers in sorted order. The remaining elements beyond index k - 1 can be ignored.

Custom Judge:

The judge will test your solution with the following code:

int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i < k; i++) {
    assert nums[i] == expectedNums[i];
}
If all assertions pass, then your solution will be accepted.

 

Example 1:

Input: nums = [1,1,2]
Output: 2, nums = [1,2,]
Explanation: Your function should return k = 2, with the first two elements of nums being 1 and 2 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
Example 2:

Input: nums = [0,0,1,1,1,2,2,3,3,4]
Output: 5, nums = [0,1,2,3,4,,,,,]
Explanation: Your function should return k = 5, with the first five elements of nums being 0, 1, 2, 3, and 4 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
 

Constraints:

1 <= nums.length <= 3 * 104
-100 <= nums[i] <= 100
nums is sorted in non-decreasing order.


"""

def remove_duplicates_in_place(nums: list[int]) -> int:
    """given an array nums in non-decreasing order, remove duplicates in place. First k elements of 
    mutated array will be unique. Elements after the kth element are undefined
    :returns k, the number of unique elements in nums
    """
    if len(nums) <= 1:
        return len(nums)
    
    current_value = nums[0]
    left :int = 0
    right :int = left + 1
    
    while right < len(nums):
        if nums[right] == current_value:
            # duplicate, find first non duplicate and move it 
            while nums[right] == current_value and right < len(nums)-1 :
                right += 1
            if right == len(nums) - 1:
                break
            left += 1
            current_value = nums[right]
            nums[left] = current_value
        else:
            # unique value, we just move past it
            current_value = nums[right]
            left += 1
            right +=1
            
    return left + 1
    

def main() -> None:
    
    nums1 = [1,2,3,4,5]
    k : int = remove_duplicates_in_place(nums1)
    print(f"{k}: {nums1}")
    
    nums2 = [0,0,1,1,2,2,]
    k = remove_duplicates_in_place(nums2)
    print(f"{k}: {nums2}")
    
    nums3 = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4, 4]
    k = remove_duplicates_in_place(nums3)
    print(f"{k}: {nums3}")
    

if __name__ == '__main__':
    main()