class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Sorting array would take O(n log n). 
        # Instead, put nums into a set for O(1) lookup speed, to drop 
        # duplicate values, and iterate over set to avoid iterating over
        # duplicate values (avoid repeating the same work).
        # A number starts a sequence if it number - 1 is not in the set.
        # Only sequence starts are walked, so each number is visited at most once.
        hashSet = set(nums)
        longest = 0

        for num in hashSet:
            # Find start of a sequence
            if (num - 1) not in hashSet:
                # Get length of sequence
                length = 1
                while num + length in hashSet:
                    length += 1
                
                # Save longest sequence
                longest = max(length, longest)
        
        return longest
            
        