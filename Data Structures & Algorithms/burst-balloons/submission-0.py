class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        # Pad the array with 1s to handle edge cases
        nums = [1] + nums + [1]
        n = len(nums)
        
        # dp[i][j] will store the max coins obtained from bursting balloons in the range (i, j) exclusive
        dp = [[0] * n for _ in range(n)]
        
        # Iterate over the length of the subarray (minimum 2 to have at least one balloon between left and right)
        for length in range(2, n):
            for left in range(n - length):
                right = left + length
                
                # k represents the index of the LAST balloon to burst in the current range (left, right)
                for k in range(left + 1, right):
                    coins = nums[left] * nums[k] * nums[right]
                    coins += dp[left][k] + dp[k][right]
                    
                    dp[left][right] = max(dp[left][right], coins)
                    
        return dp[0][n - 1]