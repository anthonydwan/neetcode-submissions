class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        output = 0
        for i in range(1, len(prices)):
            if prices[i] < buy:
                buy = prices[i]
            else:
                output = max(output, prices[i] - buy)
        
        return output
            