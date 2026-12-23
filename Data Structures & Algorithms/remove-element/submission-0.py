class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        new_pos = []
        i = 0
        for n in nums:
            if n == val:
                new_pos.append(-1)
            else:
                new_pos.append(i)
                i +=1
        

        for j in range(len(nums)):
            if new_pos[j] == -1:
                continue
            else:
                nums[new_pos[j]] = nums[j]
            

        return i