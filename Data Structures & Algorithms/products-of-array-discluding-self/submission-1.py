class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []

        suffix = [1 for i in range(len(nums))]
        c = 1
        for j in range(len(nums)-1, -1, -1):
            c *= nums[j]
            suffix[j] = c
        prefix = [1 for i in range(len(nums))]
        d = 1
        for i in range(len(nums)):
            d *= nums[i]
            prefix[i] = d
        
        for i in range(len(nums)):
            if i == 0:
                output.append(suffix[1])
            elif i == len(nums)-1:
                output.append(prefix[-2])
            else:
                output.append(prefix[i-1]*suffix[i+1])

        return output
        

