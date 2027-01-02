class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        value_to_index = {}

        for i in range(len(nums)):
            value_to_index[nums[i]] = i  
        
        for i in range(len(nums)):
            curr = nums[i]
            diff = target - curr
            if diff in value_to_index and value_to_index[diff] != i:
                return [i, value_to_index[diff]]
        
