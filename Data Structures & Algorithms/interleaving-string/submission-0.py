class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False

        # dp[i][j] will be True if s3[i+j:] can be formed by s1[i:] and s2[j:]
        dp = [[False] * (len(s2) + 1) for _ in range(len(s1) + 1)]
        
        # Base case: empty s1 and empty s2 can form an empty s3
        dp[len(s1)][len(s2)] = True

        # Work backwards from the end of the strings
        for i in range(len(s1), -1, -1):
            for j in range(len(s2), -1, -1):
                # Check if we can take a character from s1
                if i < len(s1) and s1[i] == s3[i + j] and dp[i + 1][j]:
                    dp[i][j] = True
                
                # Check if we can take a character from s2
                if j < len(s2) and s2[j] == s3[i + j] and dp[i][j + 1]:
                    dp[i][j] = True

        return dp[0][0]