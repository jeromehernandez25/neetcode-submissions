class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Take advantage of matrix being sorted in non-decreasing order and  
        # each rows' first element being greater than the previous row's last element
        # Treat the matrix as one sorted list of length ROWS*COLS
        # Calculate and use ROWS length and COLS length to index binary search
        ROWS, COLS = len(matrix), len(matrix[0])
        l, r = 0, ROWS * COLS - 1

        while l <= r:
            middle = (l + r) // 2
            # Convert flat index into a (row, col) position and save that value
            # Each row is COLS elements long so use middle // COLS
            # for row index and middle % COLS for column index 
            mid_val = matrix[middle // COLS][middle % COLS]

            if mid_val == target:
                return True
            elif mid_val < target:
                l = middle + 1
            else:
                r = middle - 1
        
        # Target still not found so target not in matrix
        return False

