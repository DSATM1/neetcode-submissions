from typing import List

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float("inf")] * n
        prices[src] = 0

        for _ in range(k + 1):
            temp = prices.copy()
            for u, v, w in flights:
                if prices[u] == float("inf"):
                    continue
                if prices[u] + w < temp[v]:
                    temp[v] = prices[u] + w
            prices = temp

        return -1 if prices[dst] == float("inf") else int(prices[dst])