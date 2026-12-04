import heapq
from typing import List


class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        # Min-heap stores (max_elevation_so_far, row, col)
        min_heap = [(grid[0][0], 0, 0)]
        visited = set()

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while min_heap:
            max_time, r, c = heapq.heappop(min_heap)

            if (r, c) in visited:
                continue
            visited.add((r, c))

            if r == n - 1 and c == n - 1:
                return max_time

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited:
                    # Wait time needed is at least the neighboring cell's elevation
                    next_time = max(max_time, grid[nr][nc])
                    heapq.heappush(min_heap, (next_time, nr, nc))

        return -1