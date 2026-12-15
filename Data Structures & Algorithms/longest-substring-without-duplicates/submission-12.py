class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        p1 = 0
        p2 = 0
        curr_max = 0
        seen = {}
        while p2 < len(s):
            if s[p2] in seen and seen[s[p2]] == 1:
                curr_max = max(curr_max, p2 - p1)
                seen[s[p1]] = 0
                p1 += 1
            else:
                seen[s[p2]] = 1
                curr_max = max(curr_max, p2 - p1 + 1)
                p2 += 1 
        return curr_max


            