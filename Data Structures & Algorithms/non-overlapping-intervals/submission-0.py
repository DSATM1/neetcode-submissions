from typing import List

class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # Sort intervals based on their start times
        intervals.sort(key=lambda x: x[0])
        
        res = 0
        prevEnd = intervals[0][1]
        
        for i in range(1, len(intervals)):
            start, end = intervals[i]
            
            # If there is no overlap
            if start >= prevEnd:
                prevEnd = end
            else:
                # Overlap detected; remove the one that ends later
                res += 1
                prevEnd = min(prevEnd, end)
                
        return res