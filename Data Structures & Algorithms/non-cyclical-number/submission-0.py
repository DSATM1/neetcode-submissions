class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        
        while n != 1 and n not in seen:
            seen.add(n)
            n = self.get_sum_of_squares(n)
            
        return n == 1
        
    def get_sum_of_squares(self, n: int) -> int:
        total_sum = 0
        while n > 0:
            digit = n % 10
            total_sum += digit ** 2
            n = n // 10
        return total_sum