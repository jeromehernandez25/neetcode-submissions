class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Use 2 pointers to keep track of current window to search
        l, r = 0, len(nums) - 1

        # Iterate until the window edges intersect
        while l <= r:
            # Calculate and save middle number to num
            middle = (l + r) // 2
            num = nums[middle]

            # Return middle index if num is target
            if num == target:
                return middle
            # Target bigger, so target in right half of current window
            elif num < target:
                l = middle + 1
            # Target smaller, so target in left half of current window
            else:
                r = middle - 1
        
        # Target not found in nums, return -1
        return -1

            
