class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()

        output = 0
        i = 0
        while i < len(nums):
            curr = 1
            while i+1 < len(nums) and nums[i+1] - nums[i] <= 1:
                if nums[i+1] - nums[i] == 0:
                    i +=1
                elif nums[i+1] - nums[i] == 1:
                    curr +=1
                    i+=1
            output = max(output, curr)
            i +=1
            
        return output