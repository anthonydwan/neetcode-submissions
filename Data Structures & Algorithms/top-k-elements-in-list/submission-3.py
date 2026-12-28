class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        for n in nums:
            counter[n] = counter.get(n,0) + 1
        
        # bucket sort from zero to max len nums inclusive
        bucket = [[] for i in range(len(nums)+1)]

        for n,v in counter.items():
            bucket[v].append(n)
        
        output = []
        # traverse top K
        for j in range(len(nums), -1, -1):
            if len(output) == k:
                return output
            for b in bucket[j]:
                output.append(b)
        
        return output   
