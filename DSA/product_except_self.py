import math


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        suffix = [0 for i in range(len(nums))]
        val = 1
        for i in range(len(nums)-1, -1,-1):
            suffix[i] = val
            val *= nums[i]
        
        print(f"suffix: {suffix}")
        result = [0 for i in range(len(nums))]
        val = 1
        for i in range(len(nums)):
            result[i] = val * suffix[i]
            val *= nums[i]
        
        return result
    
    
def prod_except_self(nums: list[int]) -> list[int]:
    results = [0] * len(nums)
    prefix_prods = [0] * len(nums)
    prefix = 1
    for i in range(0, len(nums)):
        prefix_prods[i] = prefix
        prefix *= nums[i]

    suffix_prod = 1
    for i in range(len(nums)-1, -1, -1):
        results[i] = suffix_prod * prefix_prods[i]
        suffix_prod *= nums[i]
        
    print(f"prefix_prods: {prefix_prods}")
    return results

def prod_except_self_2(nums: list[int]) -> list[int]:
    prefix_prods = [0] * len(nums)
    suffix_prods = [0] * len(nums)
    results = [0] * len(nums)
    prefix_prod = 1
    for i in range(0, len(nums)):
        prefix_prods[i] = prefix_prod
        prefix_prod *= nums[i]
    
    suffix_prod = 1
    for i in range(len(nums)-1, -1, -1):
        suffix_prods[i] = suffix_prod
        suffix_prod *= nums[i]
        
    print(f"prefix_prods: {prefix_prods}")
    print(f"suffix_prods: {suffix_prods}")
    
    for i in range(len(nums)):
        results[i] = prefix_prods[i] * suffix_prods[i]
    
    return results

def prod_except_self_3(nums: list[int]) -> list[int]:
    prefix_prods = [0] * len(nums)
    prefix = 1
    for i in range(0, len(nums)):
        prefix_prods[i] = prefix
        prefix *= nums[i]
    
    suffix_prod = 1
    for i in range(len(nums)-1, -1, -1):
        prefix_prods[i] = suffix_prod * prefix_prods[i]
        suffix_prod *= nums[i]
    
    print(f"prefix_prods: {prefix_prods}")
    return prefix_prods

nums = [2,2,3,4]
print(f"nums:   {nums}")
result = prod_except_self(nums)
print(f"results: {result}")
# expected
product = math.prod(nums)
expected = [ product // i for i in nums]
print(f"want:   {expected}")

print()
results = prod_except_self_3(nums)
print(f"results: {result}")