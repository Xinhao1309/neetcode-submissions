class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        right = -1
        left = 0
        occurances = {}
        max_length = 0
        while right < len(s) - 1:
            right += 1
            occurances[s[right]] = occurances.get(s[right], 0) + 1
            replacement = (right - left + 1) - max(occurances.values()) 
            while replacement > k and left < right:
                occurances[s[left]] = occurances.get(s[left], 0) - 1
                left += 1
                replacement = (right - left + 1) - max(occurances.values())

            max_length = max(max_length, right - left + 1)

        return max_length         
            