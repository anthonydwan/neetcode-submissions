class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        output = count = 0
        for n in nums:
            if count == 0:
                output = n
            if output == n:
                count +=1
            else:
                count -=1
            

        return output
    