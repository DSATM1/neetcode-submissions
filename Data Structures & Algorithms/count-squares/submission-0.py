from collections import defaultdict
from typing import List

class CountSquares:

    def __init__(self):
        # Store the frequency of each point
        self.pts_count = defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.pts_count[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        res = 0
        qx, qy = point
        
        # Iterate through unique points to find diagonal candidates
        for (x, y), count in self.pts_count.items():
            # A valid diagonal means the x and y distances are equal and non-zero
            if abs(qx - x) == abs(qy - y) and qx != x and qy != y:
                # Check for the remaining two points needed to form a square
                p1 = (x, qy)
                p2 = (qx, y)
                
                # If they exist, multiply their frequencies to get the number of combinations
                if p1 in self.pts_count and p2 in self.pts_count:
                    res += count * self.pts_count[p1] * self.pts_count[p2]
                    
        return res