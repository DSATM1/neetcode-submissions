class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # Create a 2D DP array initialized to 0
        dp = [[0 for j in range(len(text2) + 1)] for i in range(len(text1) + 1)]
        
        # Iterate from the end of both strings to the beginning (bottom-up DP)
        for i in range(len(text1) - 1, -1, -1):
            for j in range(len(text2) - 1, -1, -1):
                # If characters match, add 1 to the diagonal value
                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i + 1][j + 1]
                # If they don't match, take the max of the right or bottom cell
                else:
                    dp[i][j] = max(dp[i][j + 1], dp[i + 1][j])
                    
        return dp[0][0]