class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        ROWS, COLS = len(matrix), len(matrix[0])
        memo = {} # Cache to store the longest path starting from each cell

        def dfs(r, c):
            # Return cached result if already computed
            if (r, c) in memo:
                return memo[(r, c)]

            res = 1 # Minimum path length is 1 (the cell itself)
            directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                # Check bounds and strictly increasing condition
                if (0 <= nr < ROWS and 
                    0 <= nc < COLS and 
                    matrix[nr][nc] > matrix[r][c]):
                    res = max(res, 1 + dfs(nr, nc))
            
            # Cache and return the result for the current cell
            memo[(r, c)] = res
            return res

        # Run DFS from every cell and find the maximum path length
        longest_path = 0
        for r in range(ROWS):
            for c in range(COLS):
                longest_path = max(longest_path, dfs(r, c))

        return longest_path