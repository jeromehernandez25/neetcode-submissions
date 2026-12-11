class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:     
        # Set will get rid of duplicates in nums, 
        # so if set(nums) is shorter than nums, 
        # nums had duplicates so return true
        return len(set(nums)) < len(nums)