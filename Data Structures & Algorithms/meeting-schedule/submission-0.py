class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # Sort intervals based on their start times
        intervals.sort(key=lambda x: x.start)
        
        # Check adjacent intervals for any overlap
        for i in range(len(intervals) - 1):
            if intervals[i].end > intervals[i + 1].start:
                return False
                
        return True