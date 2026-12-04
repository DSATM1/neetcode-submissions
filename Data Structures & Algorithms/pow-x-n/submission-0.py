class Solution:
    def myPow(self, x: float, n: int) -> float:
        def helper(base, exponent):
            if base == 0: 
                return 0
            if exponent == 0: 
                return 1
            
            # Recursively compute half the power
            res = helper(base, exponent // 2)
            res = res * res
            
            # If the exponent is odd, multiply by the base one more time
            if exponent % 2 == 1:
                return base * res
            return res

        # Handle negative exponents
        result = helper(x, abs(n))
        return result if n >= 0 else 1 / result