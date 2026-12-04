import heapq
from typing import List


class Solution:
    def minInterval(
        self, intervals: List[List[int]], queries: List[int]
    ) -> List[int]:
        intervals.sort(key=lambda x: x[0])
        sorted_queries = sorted((q, idx) for idx, q in enumerate(queries))

        res = [-1] * len(queries)
        min_heap = []  # (interval_length, right_end)
        i = 0
        n = len(intervals)

        for q, orig_idx in sorted_queries:
            # Push all intervals that start on or before query q
            while i < n and intervals[i][0] <= q:
                left, right = intervals[i]
                length = right - left + 1
                heapq.heappush(min_heap, (length, right))
                i += 1

            # Remove intervals that ended before query q
            while min_heap and min_heap[0][1] < q:
                heapq.heappop(min_heap)

            if min_heap:
                res[orig_idx] = min_heap[0][0]

        return res