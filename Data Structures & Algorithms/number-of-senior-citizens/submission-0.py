from typing import List

class Solution:
    def countSeniors(self, details: List[str]) -> int:
        senior_count = 0
        
        for passenger in details:
            # Indices 11 and 12 hold the two-digit age:
            # [0..9] = phone, [10] = gender, [11..12] = age, [13..14] = seat
            age = int(passenger[11:13])
            if age > 60:
                senior_count += 1
                
        return senior_count