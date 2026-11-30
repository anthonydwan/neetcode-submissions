class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        output = [0]*(len(nums)*2)
        for i,n in enumerate(nums):
            output[i] = n
            output[i+len(nums)] = n
        return output