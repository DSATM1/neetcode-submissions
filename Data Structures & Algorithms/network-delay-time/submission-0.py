import heapq
from collections import defaultdict
from typing import List


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Build adjacency list: u -> list of (v, travel_time)
        adj = defaultdict(list)
        for u, v, t in times:
            adj[u].append((v, t))

        # Min-heap stores (current_time_from_k, node)
        min_heap = [(0, k)]
        shortest_time = {}

        while min_heap:
            curr_time, node = heapq.heappop(min_heap)

            # Skip if we have already finalized a shorter time for this node
            if node in shortest_time:
                continue

            shortest_time[node] = curr_time

            for neighbor, weight in adj[node]:
                if neighbor not in shortest_time:
                    heapq.heappush(min_heap, (curr_time + weight, neighbor))

        # Every node from 1 to n must be reached
        if len(shortest_time) < n:
            return -1

        # All nodes receive the signal once the slowest reachable node gets it
        return max(shortest_time.values())
        