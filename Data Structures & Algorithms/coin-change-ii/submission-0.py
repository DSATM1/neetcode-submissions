from typing import List

class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[i] represents the number of ways to make the amount i
        dp = [0] * (amount + 1)
        
        # Base case: 1 way to make amount 0 (using no coins)
        dp[0] = 1
        
        # Iterate through each coin
        for coin in coins:
            # Update the dp array for all amounts from 'coin' to 'amount'
            for i in range(coin, amount + 1):
                dp[i] += dp[i - coin]
                
        return dp[amount]