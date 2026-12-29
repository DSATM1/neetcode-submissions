from typing import List


class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n = len(grid)
        total = n * n

        # Expected sums for 1..n^2
        expected_sum = total * (total + 1) // 2
        expected_sq_sum = total * (total + 1) * (2 * total + 1) // 6

        # Actual sums from grid
        actual_sum = 0
        actual_sq_sum = 0
        for row in grid:
            for val in row:
                actual_sum += val
                actual_sq_sum += val * val

        # diff = a - b
        diff = actual_sum - expected_sum
        # sq_diff = a^2 - b^2 = (a - b)(a + b)
        sq_diff = actual_sq_sum - expected_sq_sum

        # sum_ab = a + b
        sum_ab = sq_diff // diff

        repeated = (diff + sum_ab) // 2
        missing = repeated - diff

        return [repeated, missing]