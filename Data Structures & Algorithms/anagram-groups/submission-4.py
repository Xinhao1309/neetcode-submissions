class Solution:
    
    def groupAnagrams(self , strs: list[str]) -> list[list[str]]:
        frequency_to_indexList = {}
        
        for i in range(len(strs)):
            frequency = {}
            curr_str = strs[i]

            for char in curr_str:
                frequency[char] = frequency.get(char, 0) + 1
            frequency = tuple(sorted(frequency.items()))

            if frequency in frequency_to_indexList:
                frequency_to_indexList.get(frequency).append(i)
            else:
                frequency_to_indexList[frequency] = [i]
        
        res = []
        for _, index_list in frequency_to_indexList.items():
            curr = []
            for index in index_list:
                curr.append(strs[index])
            res.append(curr)
        return res

            
        

