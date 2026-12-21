from collections import Counter


class Solution:
    def maxDifference(self, s: str) -> int:
        freq = Counter(s)

        max_odd = max(c for c in freq.values() if c % 2 == 1)
        min_even = min(c for c in freq.values() if c % 2 == 0)

        return max_odd - min_even