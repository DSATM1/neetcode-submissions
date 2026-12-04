class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        # Iterate from the end of the array to the beginning
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            
            # If the digit is 9, it becomes 0 and we carry over the 1 to the next iteration
            digits[i] = 0
            
        # If the loop finishes, it means all digits were 9 (e.g., [9, 9, 9] -> [0, 0, 0])
        # We need to add a 1 at the beginning
        return [1] + digits