class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Initialize a row with 1s, as there is only 1 path to cells in the first row
        dp = [1] * n
        
        # Iterate through the remaining rows
        for i in range(1, m):
            for j in range(1, n):
                # The number of paths to the current cell is the sum of paths 
                # from the cell above (dp[j]) and the cell to the left (dp[j-1])
                dp[j] += dp[j - 1]
                
        return dp[-1]