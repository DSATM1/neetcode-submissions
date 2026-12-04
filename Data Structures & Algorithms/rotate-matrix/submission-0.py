class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        # Step 1: Reverse the matrix vertically
        matrix.reverse()
        
        # Step 2: Transpose the matrix
        n = len(matrix)
        for i in range(n):
            for j in range(i):
                # Swap elements across the diagonal
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]