class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Convert s to remove capitalization, whitespace, and punctuation.
        # have pointers at the ends of the string converging inward
        # stop loop when pointers meet
        # if at anytime the characters between the 2 pointers not equal
        # return false

        parsed_string = ""
        for c in s:
            if c.isalnum():
                parsed_string += c.lower()

        l, r = 0, len(parsed_string) - 1
        while l < r:
            if parsed_string[l] != parsed_string[r]:
                return False
            
            l += 1
            r -= 1

        return True