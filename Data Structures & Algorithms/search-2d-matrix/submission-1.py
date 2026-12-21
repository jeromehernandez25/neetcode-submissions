class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Take advantage of the first elements in each row being non-decreasing order
        # Do binary search on the 1st element on every row to find target row
        # Perform standard binary search on the row

        # Save boundaries of where target row could be as top_row and bot_row
        top_row, bot_row = 0, len(matrix) - 1
        # Perform binary search on first elements of each row
        while top_row <= bot_row:
            mid_row = (top_row + bot_row) // 2
            mid_val = matrix[mid_row][0] 

            if mid_val == target:
                return True
            elif mid_val > target:
                bot_row = mid_row - 1
            else:
                top_row = mid_row + 1

        # After binary search, bot_row ends up as the last row whose
        # first element is less than target
        # So if bot_row has a row index less than 0, target not in matrix
        target_row = bot_row
        if target_row < 0:
            return False
        
        # Perform standard binary search on bot_row to find target
        l, r = 0, len(matrix[bot_row]) - 1
        while l <= r:
            mid_col = (l + r) // 2
            mid_val = matrix[target_row][mid_col]

            if mid_val == target:
                return True
            elif mid_val > target:
                r = mid_col - 1
            else:
                l = mid_col + 1
        
        # If target not found after binary search, target not in matrix, false
        return False