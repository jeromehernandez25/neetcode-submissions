class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Iterates over s and each character is visited at most once. O(n)
        # Use left and right pointer to keep track of sliding window.
        # Create dictionary seen that stores the most recent index of each character.
        # Use dictionary to correctly adjust left pointer when duploicates are found.
        seen = {}
        best = 0
        l = 0
        
        for r in range(len(s)):
            if s[r] in seen:
                # If character already in seen, use max() to move left pointer as 
                # the previous occurence might be outside current window, and
                # the pointer should never move backward
                l = max(seen[s[r]] + 1, l)

            # Update index of current character in seen
            seen[s[r]] = r
            # Calculate current window length, compare to best and keep best length
            best = max(r - l + 1, best)

        return best