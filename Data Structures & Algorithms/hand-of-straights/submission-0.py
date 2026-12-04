import heapq
from collections import Counter
from typing import List


class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)
        min_heap = list(count.keys())
        heapq.heapify(min_heap)

        while min_heap:
            start = min_heap[0]

            # Form a group starting at `start` for each remaining copy of `start`
            for offset in range(groupSize):
                card = start + offset
                if count[card] == 0:
                    return False

                count[card] -= 1

                # Only pop when `card` is at the top of the heap and exhausted
                if count[card] == 0:
                    if card != min_heap[0]:
                        return False
                    heapq.heappop(min_heap)

        return True