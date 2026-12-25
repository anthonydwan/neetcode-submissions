class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        c = nums[0]
        count = 1
        for i in range(1, len(nums)):
            if nums[i] == c:
                count +=1
            else:
                count -=1
            if count <= 0:
                c = nums[i]

        return c
    