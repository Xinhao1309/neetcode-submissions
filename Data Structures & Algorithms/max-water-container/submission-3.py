class Solution:
    def maxArea(self, heights: List[int]) -> int:
        curr_max = 0
        for i in range(len(heights)):
            if heights[i] == 0:
                continue
            r = len(heights) - 1
            while i < r and (r - i) > curr_max / heights[i]:
                if (r - i) * min(heights[r], heights[i]) > curr_max:
                    curr_max = (r-i) * min(heights[r], heights[i])
                r -= 1
        
        return curr_max


