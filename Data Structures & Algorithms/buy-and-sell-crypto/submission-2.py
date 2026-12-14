class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Write a function that iterates through the prices array a single time.
        # When the current value is less than lowest, record new lowest
        # When the current value is more than lowest, we compare the previous 
        # best difference and current difference and record the larger one 
        best = 0
        lowest = prices[0]

        for p in prices:
            if p < lowest:
                lowest = p
            else:
                best = max(p - lowest, best)
        
        return best