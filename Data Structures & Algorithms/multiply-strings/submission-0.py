class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        # If either number is zero, the product is zero
        if num1 == "0" or num2 == "0":
            return "0"

        # The maximum possible length of the product is the sum of both lengths
        res = [0] * (len(num1) + len(num2))

        # Reverse strings to start multiplying from the least significant digits
        num1, num2 = num1[::-1], num2[::-1]

        for i in range(len(num1)):
            for j in range(len(num2)):
                # Multiply the current digits
                digit_product = int(num1[i]) * int(num2[j])
                
                # Add the product to the corresponding position in the result array
                res[i + j] += digit_product
                
                # Handle the carry over for the next position
                res[i + j + 1] += res[i + j] // 10
                res[i + j] = res[i + j] % 10

        # Reverse the result array back to normal order
        res = res[::-1]
        
        # Skip any leading zeros
        start = 0
        while start < len(res) and res[start] == 0:
            start += 1
            
        # Convert the remaining digits to a string and return
        return "".join(map(str, res[start:]))