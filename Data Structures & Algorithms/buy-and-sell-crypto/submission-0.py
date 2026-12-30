class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        l, maxprof = 0, 0        
        r = 1
        
        while r < len(prices):
            if prices[r] > prices[l]:
                prof = prices[r] - prices[l]
                maxprof = max(maxprof,prof)
                r += 1
            
            else:
                l = r
                r += 1

        
        return maxprof
