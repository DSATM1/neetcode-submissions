from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # cache for memoization: (index, buying state) -> max profit
        dp = {}
        
        def dfs(i, buying):
            if i >= len(prices):
                return 0
            if (i, buying) in dp:
                return dp[(i, buying)]
            
            if buying:
                # Option 1: Buy today (subtract price, switch state to not buying)
                buy = dfs(i + 1, not buying) - prices[i]
                # Option 2: Cooldown/Wait today
                cooldown = dfs(i + 1, buying)
                dp[(i, buying)] = max(buy, cooldown)
            else:
                # Option 1: Sell today (add price, switch state to buying, force 1 day cooldown by doing i + 2)
                sell = dfs(i + 2, not buying) + prices[i]
                # Option 2: Cooldown/Wait today
                cooldown = dfs(i + 1, buying)
                dp[(i, buying)] = max(sell, cooldown)
                
            return dp[(i, buying)]
        
        return dfs(0, True)