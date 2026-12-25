class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        counter = {}
        for n in nums:
            counter[n] = counter.get(n,0) + 1
        

        bucket = [[] for i in range(len(nums)+1)]
        for k, v in counter.items():
            bucket[v].append(k)
        

        for i in range(len(bucket)-1, -1 , -1):
            if len(bucket[i]) > 0:
                return bucket[i][0]