from typing import List


class Solution:

  def jump(self, nums: List[int]) -> int:
    jumps = 0
    l = r = 0

    # Stop once the right boundary reaches or passes the last index
    while r < len(nums) - 1:
      farthest = 0
      # Find the farthest index reachable from the current window [l, r]
      for i in range(l, r + 1):
        farthest = max(farthest, i + nums[i])

      # Move to the next window
      l = r + 1
      r = farthest
      jumps += 1

    return jumps