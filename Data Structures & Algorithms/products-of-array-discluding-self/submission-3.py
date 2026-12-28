class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        suffix = [1 for i in range(len(nums))]
        c = 1
        for i in range(len(nums)-1, -1, -1):
            c *= nums[i]
            suffix[i] = c
        pref = 1
        for i in range(len(nums)):
            if i == 0:
                output.append(suffix[1])
            else:
                pref *= nums[i-1]
                if i == len(nums)-1:
                    output.append(pref)
                else:
                    output.append(pref*suffix[i+1])

        return output
        

