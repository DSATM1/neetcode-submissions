class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        cache = {}

        def dfs(i, j):
            # Check if the result is already in the cache
            if (i, j) in cache:
                return cache[(i, j)]
            
            # Base cases: if we've reached the end of the pattern
            if j >= len(p):
                return i >= len(s)
            
            # Check if the current characters match
            match = i < len(s) and (s[i] == p[j] or p[j] == '.')

            # If the next character in the pattern is a '*', we have a choice
            if j + 1 < len(p) and p[j + 1] == '*':
                # Choice 1: Skip the '*' and the preceding element (use it 0 times)
                # Choice 2: Use the '*' (if current chars match, move string pointer)
                cache[(i, j)] = dfs(i, j + 2) or (match and dfs(i + 1, j))
                return cache[(i, j)]
            
            # If no '*', standard match requires both characters to match and both pointers to increment
            if match:
                cache[(i, j)] = dfs(i + 1, j + 1)
                return cache[(i, j)]
            
            # If neither condition is met, it's not a match
            cache[(i, j)] = False
            return False

        return dfs(0, 0)