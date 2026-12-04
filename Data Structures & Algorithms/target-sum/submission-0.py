from typing import List

class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # Dictionary to store the number of ways to reach a specific sum at a specific index
        # Key: (index, current_sum) -> Value: number of ways
        memo = {}

        def dfs(i, current_sum):
            # Base case: when we've processed all numbers
            if i == len(nums):
                return 1 if current_sum == target else 0
            
            # If the result is already computed, return it from the cache
            if (i, current_sum) in memo:
                return memo[(i, current_sum)]
            
            # Explore both choices: adding and subtracting the current number
            add = dfs(i + 1, current_sum + nums[i])
            subtract = dfs(i + 1, current_sum - nums[i])
            
            # Cache and return the sum of ways from both branches
            memo[(i, current_sum)] = add + subtract
            return memo[(i, current_sum)]

        # Start the recursion from index 0 with an initial sum of 0
        return dfs(0, 0)