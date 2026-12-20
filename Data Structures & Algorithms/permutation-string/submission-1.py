class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        s2_window = {}
        s1_window = {}

        # first we build the s1_window
        for char in s1:
            s1_window[char] = s1_window.get(char, 0) + 1

        p1 = 0 
        p2 = len(s1) - 1

        for i in range(len(s1)):
            s2_window[s2[i]] = s2_window.get(s2[i], 0) + 1
        if s2_window == s1_window:
            return True
        while p2 < len(s2) - 1:
            p2 += 1 
            s2_window[s2[p2]] = s2_window.get(s2[p2], 0) + 1
            s2_window[s2[p1]] -= 1
            if s2_window[s2[p1]] == 0: 
                del s2_window[s2[p1]]
            p1 += 1 
            if s1_window == s2_window:
                return True
        
        return False
