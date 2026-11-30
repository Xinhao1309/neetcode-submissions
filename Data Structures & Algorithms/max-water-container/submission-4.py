
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        
        curr_max = (r - l) * min(heights[l], heights[r])

        while l < r:
            if heights[l] <= heights[r]:
                l+=1
            else:   
                r -= 1
            curr_max = max(curr_max, (r-l) * min(heights[l], heights[r]))
        return curr_max