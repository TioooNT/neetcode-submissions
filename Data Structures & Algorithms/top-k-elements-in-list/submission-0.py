class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ans = []
        cntls = [0]*2001
        buckets = [[] for _ in range(len(nums)+1)]

        for i in range(len(nums)):
            cntls[nums[i]+1000] += 1

        for i in range(2001):
            buckets[cntls[i]].append(i-1000)
        
        i = -1
        for _ in range(k):
            while len(buckets[i]) == 0:
                i -= 1
            ans.append(buckets[i][-1])
            buckets[i].pop()
        
        return ans

