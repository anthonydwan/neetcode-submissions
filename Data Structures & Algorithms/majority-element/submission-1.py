class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        counter = {}
        for n in nums:
            counter[n] = counter.get(n,0) + 1
        
        m = 0
        for k,v in counter.items():
            if v > m:
                m = v
                output = k
        
        return output
    