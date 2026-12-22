from typing import List


class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        next_greater = {}
        stack: List[int] = []  # monotonically decreasing stack of elements in nums2

        for num in nums2:
            while stack and num > stack[-1]:
                smaller = stack.pop()
                next_greater[smaller] = num
            stack.append(num)

        # Elements left on the stack have no greater element to their right
        return [next_greater.get(num, -1) for num in nums1]