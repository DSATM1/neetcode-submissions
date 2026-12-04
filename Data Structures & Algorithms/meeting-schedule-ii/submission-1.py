"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # Separate start and end times
        start_times = sorted([i.start for i in intervals])
        end_times = sorted([i.end for i in intervals])
        
        s = 0
        e = 0
        count = 0
        max_rooms = 0
        
        while s < len(intervals):
            if start_times[s] < end_times[e]:
                count += 1
                s += 1
            else:
                count -= 1
                e += 1
            max_rooms = max(max_rooms, count)
            
        return max_rooms