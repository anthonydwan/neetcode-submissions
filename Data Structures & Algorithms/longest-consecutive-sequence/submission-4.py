class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nSet = set(nums)
        output = 0
        for n in nSet:
            # this is the lowest number for a start
            if n-1 not in nSet:
                curr = 1
                i = n
                while i+1 in nSet:
                    curr +=1
                    i +=1
                output = max(output, curr)
        return output
