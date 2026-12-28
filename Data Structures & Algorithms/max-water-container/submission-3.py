class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0 
        r = len(heights)-1
        output = 0
        while l < r:
            lh = heights[l]
            rh = heights[r]
            output = max(output, min(lh, rh)*(r-l))
            if rh > lh:
                l +=1
            else:
                r -=1
        
        return output