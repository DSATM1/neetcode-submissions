class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            # Extract the i-th bit from n
            bit = (n >> i) & 1
            # Place it in the reversed position (31 - i)
            res = res | (bit << (31 - i))
        return res