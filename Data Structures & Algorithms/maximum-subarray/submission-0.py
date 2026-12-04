from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sub = nums[0]
        cur_sum = 0

        for n in nums:
            # If the running sum drops below 0, it won't help future subarrays,
            # so reset it before adding the current element.
            if cur_sum < 0:
                cur_sum = 0
            cur_sum += n
            max_sub = max(max_sub, cur_sum)

        return max_sub