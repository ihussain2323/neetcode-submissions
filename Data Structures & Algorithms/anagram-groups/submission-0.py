class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        ans = []
        count = 0 
        groups = {}
        if len(strs) == 1:
            ans.append(strs)
            return ans
        for i in strs:
            letters = sorted(i)
            sorted_word = "".join(letters)
            if sorted_word not in groups:
                groups[sorted_word] = []
                groups[sorted_word].append(i)
            else:
                groups[sorted_word].append(i)
        for i in groups:
            ans.append(groups[i])
        return ans    
        

            

        

        