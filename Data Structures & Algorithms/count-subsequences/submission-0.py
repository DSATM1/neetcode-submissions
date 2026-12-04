class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        cache = {}
        
        def dfs(i, j):
            # Base case: if we have matched all characters in t
            if j == len(t):
                return 1
            # Base case: if we reach the end of s without fully matching t
            if i == len(s):
                return 0
            
            # Return cached result if already computed
            if (i, j) in cache:
                return cache[(i, j)]
            
            # If characters match, we can either:
            # 1. Include s[i] in our subsequence (move both i and j)
            # 2. Skip s[i] and see if we can match t[j] later (move only i)
            if s[i] == t[j]:
                cache[(i, j)] = dfs(i + 1, j + 1) + dfs(i + 1, j)
            # If characters don't match, we can only skip s[i]
            else:
                cache[(i, j)] = dfs(i + 1, j)
                
            return cache[(i, j)]
        
        return dfs(0, 0)