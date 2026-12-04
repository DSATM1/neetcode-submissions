import math

class Solution:
    def reverse(self, x: int) -> int:
        MIN = -2147483648  # -2^31
        MAX = 2147483647   # 2^31 - 1
        
        res = 0
        while x:
            # Emulate C++ truncating division and modulo for negative numbers
            digit = int(math.fmod(x, 10))
            x = int(x / 10)
            
            # Check for positive overflow before multiplying by 10
            if res > MAX // 10 or (res == MAX // 10 and digit > MAX % 10):
                return 0
                
            # Check for negative overflow before multiplying by 10
            # Note: int(MIN / 10) gives -214748364
            if res < int(MIN / 10) or (res == int(MIN / 10) and digit < -8):
                return 0
                
            res = (res * 10) + digit
            
        return res