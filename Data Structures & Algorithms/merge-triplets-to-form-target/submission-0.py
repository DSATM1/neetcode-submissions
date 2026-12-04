from typing import List


class Solution:

    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        found = [False, False, False]

        for t in triplets:
            # Skip triplets that would exceed target in any position
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue

            # Mark each target coordinate that this valid triplet matches
            for i in range(3):
                if t[i] == target[i]:
                    found[i] = True

        return all(found)