class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # build the hashmap for string 1:

        hashmap1 = {}
        for char in s:
            hashmap1[char] = hashmap1.get(char, 0) + 1
        
        hashmap2 = {}
        for char in t:
            hashmap2[char] = hashmap2.get(char, 0) + 1 
        
        return hashmap1 == hashmap2 
        

            
