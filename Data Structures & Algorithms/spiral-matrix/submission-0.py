class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        res = []
        left, right = 0, len(matrix[0])
        top, bottom = 0, len(matrix)

        while left < right and top < bottom:
            # Traverse from left to right along the top row
            for i in range(left, right):
                res.append(matrix[top][i])
            top += 1

            # Traverse from top to bottom along the rightmost column
            for i in range(top, bottom):
                res.append(matrix[i][right - 1])
            right -= 1

            # Check if pointers crossed (needed for non-square matrices)
            if not (left < right and top < bottom):
                break

            # Traverse from right to left along the bottom row
            for i in range(right - 1, left - 1, -1):
                res.append(matrix[bottom - 1][i])
            bottom -= 1

            # Traverse from bottom to top along the leftmost column
            for i in range(bottom - 1, top - 1, -1):
                res.append(matrix[i][left])
            left += 1

        return res