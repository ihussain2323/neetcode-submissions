class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        ans = []
        for i in nums:
            counts[i] = counts.get(i,0) + 1
        counts = sorted(counts, key = counts.get, reverse="True")

        for i in range(k):
            ans.append(counts[i])
        return ans
             
        


        