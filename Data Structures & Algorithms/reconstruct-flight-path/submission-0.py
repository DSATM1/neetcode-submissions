from collections import defaultdict, deque
from typing import List


class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph: dict[str, deque[str]] = defaultdict(deque)

        for src, dst in sorted(tickets):
            graph[src].append(dst)

        route: list[str] = []

        def dfs(airport: str) -> None:
            while graph[airport]:
                next_airport = graph[airport].popleft()
                dfs(next_airport)
            route.append(airport)

        dfs("JFK")
        return route[::-1]