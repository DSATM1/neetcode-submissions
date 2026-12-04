class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        
        # Iterate until there is no carry
        while b != 0:
            # (a & b) << 1 gets the carry, and we mask it to 32 bits
            carry = (a & b) << 1
            
            # a ^ b gets the sum without the carry, masked to 32 bits
            a = (a ^ b) & mask
            b = carry & mask
            
        # If 'a' is a negative 32-bit integer, we need to restore Python's negative sign
        max_int = 0x7FFFFFFF
        return a if a <= max_int else ~(a ^ mask)