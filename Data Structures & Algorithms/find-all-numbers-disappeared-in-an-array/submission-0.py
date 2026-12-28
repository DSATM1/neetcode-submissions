from typing import List


class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        # Mark each seen value x by negating the element at index x - 1.
        for num in nums:
            idx = abs(num) - 1
            if nums[idx] > 0:
                nums[idx] = -nums[idx]

        # Indices that remain positive correspond to numbers (i + 1) that never appeared.
        return [i + 1 for i in range(len(nums)) if nums[i] > 0]