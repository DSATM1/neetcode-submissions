from collections import defaultdict, deque
from typing import List


class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # Step 1: Initialize graph nodes for every unique character
        adj = {ch: set() for word in words for ch in word}
        in_degree = {ch: 0 for ch in adj}

        # Step 2: Build directed edges from adjacent word pairs
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            min_len = min(len(w1), len(w2))

            # Invalid if w1 is longer and w2 is an exact prefix of w1
            if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
                return ""

            for j in range(min_len):
                if w1[j] != w2[j]:
                    if w2[j] not in adj[w1[j]]:
                        adj[w1[j]].add(w2[j])
                        in_degree[w2[j]] += 1
                    break

        # Step 3: Kahn's algorithm for topological sort
        queue = deque([ch for ch, deg in in_degree.items() if deg == 0])
        order = []

        while queue:
            curr = queue.popleft()
            order.append(curr)

            for nxt in adj[curr]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    queue.append(nxt)

        # If not all unique characters were placed, a cycle exists
        if len(order) != len(adj):
            return ""

        return "".join(order)