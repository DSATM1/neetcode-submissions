class Solution:
    def checkValidString(self, s: str) -> bool:
        low = 0   # Minimum possible open '(' count (treating '*' as ')' or '')
        high = 0  # Maximum possible open '(' count (treating '*' as '(')

        for ch in s:
            if ch == '(':
                low += 1
                high += 1
            elif ch == ')':
                low -= 1
                high -= 1
            else:  # ch == '*'
                low -= 1   # If '*' acts as ')'
                high += 1  # If '*' acts as '('

            # Too many ')' even if every '*' was '('
            if high < 0:
                return False

            # 'low' can't drop below 0 because '*' can act as empty "" or ')'
            if low < 0:
                low = 0

        # Valid only if 0 open parentheses is achievable at the end
        return low == 0