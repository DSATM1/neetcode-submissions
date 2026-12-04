class Solution:
    def countBits(self, n: int) -> list[int]:
        dp = [0] * (n + 1)
        offset = 1
        
        for i in range(1, n + 1):
            # When we hit a new power of 2 (e.g., 2, 4, 8, 16), update the offset
            if offset * 2 == i:
                offset = i
            
            # The number of 1s is 1 + the number of 1s in (i - current highest power of 2)
            dp[i] = 1 + dp[i - offset]
            
        return dp