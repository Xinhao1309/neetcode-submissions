class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # first we sort the array so that we can perform two sort later 
        nums.sort()
        result = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            fixated = nums[i]
            desired = 0 - fixated
            l = i + 1
            r = len(nums) - 1
            
            while l < r:
                left = nums[l]
                right = nums[r]
                sum = left + right
                if sum == desired:
                    result.append([nums[i], left, right])
                    while l < r and nums[l] == left:
                        l += 1
                    while l < r and nums[r] == right:
                        r -= 1
                elif sum < desired:
                    l += 1
                else:
                    r -= 1

        return result